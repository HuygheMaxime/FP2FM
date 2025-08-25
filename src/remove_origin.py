import pickle
from anytree import Node, RenderTree
import sys

def load_pkl_file(file_path):
    with open(file_path, 'rb') as file:
        return pickle.load(file)

def save_pkl_file(tree, file_path):
    with open(file_path, 'wb') as file:
        pickle.dump(tree, file, pickle.HIGHEST_PROTOCOL)

def remove_origin_attribute(node):
    if hasattr(node, 'origin'):
        delattr(node, 'origin')
    
    for child in node.children:
        remove_origin_attribute(child)

def print_tree(tree_root):
    class txt:
        RED='\033[0;31m'
        BLUE='\033[0;34m'
        PURPLE='\033[0;35m'
        PINK='\033[38;5;213m'
        ENDC = '\033[0m'
        
    for pre, fill, node in RenderTree(tree_root):
        if node.constraints:
            if "mandatory" in node.constraints:
                print(f"{pre}{node.name} : {txt.RED}{node.constraints}{txt.ENDC}")
            elif "optional" in node.constraints:
                print(f"{pre}{node.name} : {txt.BLUE}{node.constraints}{txt.ENDC}")
            elif "OR" in node.constraints:
                print(f"{pre}{node.name} : {txt.PINK}{node.constraints}{txt.ENDC}")
            else:
                print(f"{pre}{node.name} : {txt.PURPLE}{node.constraints}{txt.ENDC}")
        else:
            print(f"{pre}{node.name}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python remove_origin.py <input_pkl> <output_pkl>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    if not input_file.endswith('.pkl'):
        input_file += '.pkl'
    if not output_file.endswith('.pkl'):
        output_file += '.pkl'
    
    try:
        print(f"Loading {input_file}")
        tree = load_pkl_file(input_file)
        
        print("Remove attributs 'origin'")
        remove_origin_attribute(tree)
        
        print(f"Save in {output_file}")
        save_pkl_file(tree, output_file)    
        print_tree(tree)
             
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)
