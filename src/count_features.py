import os
import sys
import pickle
from anytree import Node, RenderTree, PreOrderIter

def load_pkl_file(file_path):
    with open(file_path, 'rb') as file:
        return pickle.load(file)

def count_nodes(root):
    total_nodes = len(list(PreOrderIter(root)))
    leaf_nodes = len([node for node in PreOrderIter(root) if node.is_leaf])
    internal_nodes = total_nodes - leaf_nodes
    
    print(f"Number of total features: {total_nodes}")
    print(f"Number of values (leaves): {leaf_nodes}")
    print(f"Number of features (not leaves): {internal_nodes}")
    
    return total_nodes, leaf_nodes, internal_nodes

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script.py <pkl_file>")
        sys.exit(1)
    
    pkl_file = sys.argv[1]
    tree_root = load_pkl_file(pkl_file)
    total, leaves, internal = count_nodes(tree_root)

