import pickle
from anytree import Node, RenderTree
import os
import sys

pkl_name = sys.argv[1]

class txt:
    RED='\033[0;31m'
    BLUE='\033[0;34m'
    PURPLE='\033[0;35m'
    PINK='\033[38;5;213m'
    ENDC = '\033[0m'


def print_node_with_origin(node):
    print(f"Node: {node.name}")
    try:
        print(f"Origin: {node.origin}")
    except AttributeError as e:
        print(f"Error: {e}")
    print(f"{node.constraints}")
    print("---")
    for child in node.children:
        print_node_with_origin(child)
        
def print_tree(tree_root):
    for pre, fill, node in RenderTree(tree_root):
        if node.constraints != None :
            if "mandatory" in node.constraints:
                print("%s%s : %s%s%s %s" % (pre, node.name, txt.RED, node.constraints, txt.ENDC, len(node.origin)))
            elif "optional" in node.constraints:
                print("%s%s : %s%s%s %s" % (pre, node.name, txt.BLUE, node.constraints, txt.ENDC, len(node.origin)))
            elif "OR" in node.constraints:
                print("%s%s : %s%s%s %s" % (pre, node.name, txt.PINK, node.constraints, txt.ENDC, len(node.origin)))
            else:
                print("%s%s : %s%s%s %s" % (pre, node.name, txt.PURPLE, node.constraints, txt.ENDC, len(node.origin)))
        else:
            print("%s%s" % (pre, node.name))

with open(pkl_name, 'rb') as file:
    merged_tree = pickle.load(file)

#print_node_with_origin(merged_tree)
print_tree(merged_tree)
