import pickle
from anytree import Node, RenderTree
import os
import sys

pkl_name = sys.argv[1]

def print_node_with_origin(node, max_depth):
    if node.depth > max_depth[0]:
        max_depth[0] = node.depth
        print(f"New depth: {max_depth[0]}")
    for child in node.children:
        print_node_with_origin(child, max_depth)
    return max_depth[0]

with open(pkl_name, 'rb') as file:
    merged_tree = pickle.load(file)

max_depth = [0] 
max_depth[0] = print_node_with_origin(merged_tree, max_depth)
print(f"Max depth : {max_depth[0]}")
