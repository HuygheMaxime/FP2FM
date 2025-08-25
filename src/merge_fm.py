import os
import sys
import pickle
from anytree import Node, RenderTree

def load_pkl_file(file_path):
    with open(file_path, 'rb') as file:
        return pickle.load(file)

def merge_nodes(node1, node2):
    if node1.constraints and node2.constraints:
        node1.constraints = list(set(node1.constraints + node2.constraints))
    
    if hasattr(node1, 'origin') and hasattr(node2, 'origin'):
        node1.origin = list(set(node1.origin + node2.origin))
    
    existing_children = {child.name: child for child in node1.children}
    
    for child2 in node2.children:
        if child2.name in existing_children:
            merge_nodes(existing_children[child2.name], child2)
        else:
            child2.parent = node1

def merge_pkl_trees(folder_path, output_file):
    pkl_files = [f for f in os.listdir(folder_path) if f.endswith('.pkl')]
    
    if not pkl_files:
        print("No .pkl files found in the folder.")
        return None
    
    merged_tree = load_pkl_file(os.path.join(folder_path, pkl_files[0]))
    print(f"[1/{len(pkl_files)}] loading {pkl_files[0]}")
    
    for i, pkl_file in enumerate(pkl_files[1:], 2):
        print(f"[{i}/{len(pkl_files)}] merge with {pkl_file}")
        current_tree = load_pkl_file(os.path.join(folder_path, pkl_file))
        merge_nodes(merged_tree, current_tree)
    
    with open(output_file, 'wb') as f:
        pickle.dump(merged_tree, f, pickle.HIGHEST_PROTOCOL)
    
    return merged_tree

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
                print(f"{pre}{node.name} : {txt.RED}{node.constraints}{txt.ENDC} {len(node.origin)}")
            elif "optional" in node.constraints:
                print(f"{pre}{node.name} : {txt.BLUE}{node.constraints}{txt.ENDC} {len(node.origin)}")
            elif "OR" in node.constraints:
                print(f"{pre}{node.name} : {txt.PINK}{node.constraints}{txt.ENDC} {len(node.origin)}")
            else:
                print(f"{pre}{node.name} : {txt.PURPLE}{node.constraints}{txt.ENDC} {len(node.origin)}")
        else:
            print(f"{pre}{node.name}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python script.py <pkl_folder> <pkl_output>")
        sys.exit(1)
    
    folder_path = sys.argv[1]
    output_file = sys.argv[2]
    
    if not output_file.endswith('.pkl'):
        output_file += '.pkl'
    
    merged_tree = merge_pkl_trees(folder_path, output_file)
    if merged_tree:
        print("\nFM merged :")
        print_tree(merged_tree)
