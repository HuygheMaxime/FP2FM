import json
from anytree import Node, RenderTree
import os
import sys
import random
import pickle

folder = sys.argv[1]
folder_path = "./"+folder
pkl_name = sys.argv[2]
tree_pkl = pkl_name+".pkl"

print(f"Folder: {folder_path}, result: {tree_pkl}")

ignoredAttribute = ['window.canvas.baseURI',
'window.canvas.nextSibling.baseURI',
'window.canvas.previousSibling.baseURI',
'window.canvas.nextElementSibling.baseURI',
'window.canvas.nextElementSibling.nextSibling.baseURI',
'window.canvas.nextElementSibling.firstChild.baseURI',
'window.canvas.nextElementSibling.attributes.0.baseURI',
'window.canvas.previousElementSibling.baseURI',
'window.canvas.previousElementSibling.previousSibling.baseURI',
'window.canvas.previousElementSibling.firstChild.baseURI',
'window.canvas.previousElementSibling.previousElementSibling.baseURI',
'window.canvas.previousElementSibling.previousElementSibling.previousSibling.baseURI',
'window.canvas.previousElementSibling.previousElementSibling.firstChild.baseURI',
'window.canvas.previousElementSibling.attributes.1.baseURI',
'window.canvas.previousElementSibling.attributes.0.baseURI',
'window.canvas.attributes.2.baseURI',
'window.canvas.attributes.1.baseURI',
'window.canvas.attributes.0.baseURI',
'window.canvas.offsetParent.baseURI',
'window.canvas.offsetParent.previousSibling.baseURI',
'window.canvas.offsetParent.parentNode.baseURI',
'window.canvas.offsetParent.previousElementSibling.baseURI',
'window.performance.timeOrigin',
'window.performance.timing.navigationStart',
'window.performance.timing.unloadEventStart',
'window.performance.timing.unloadEventEnd',
'window.performance.timing.fetchStart',
'window.performance.timing.domainLookupStart',
'window.performance.timing.domainLookupEnd',
'window.performance.timing.connectStart',
'window.performance.timing.connectEnd',
'window.performance.timing.requestStart',
'window.performance.timing.responseStart',
'window.performance.timing.responseEnd',
'window.performance.timing.domLoading',
'window.performance.timing.domInteractive',
'window.performance.timing.domContentLoadedEventStart',
'window.performance.timing.domContentLoadedEventEnd',
'window.performance.timing.domComplete',
'window.performance.timing.loadEventStart',
'window.performance.timing.loadEventEnd',
'window.navigator.connection.downlink',
'window.navigation.currentEntry.key',
'window.navigation.currentEntry.id',
'window.navigation.currentEntry.url',
#'window.navigator.connection.rtt',
#'window.navigator.connection.effectiveType',
'window.location.href',
'window.location.hash',
'window.document.URL',
'window.document.documentURI',
'window.document.baseURI',
'window.performance.memory.totalJSHeapSize',
'window.console.memory.totalJSHeapSize',
"components.fonts.duration",
"components.domBlockers.duration",
"components.fontPreferences.duration",
"components.audio.duration",
"components.screenFrame.duration",
"components.osCpu.duration",
"components.languages.duration",
"components.colorDepth.duration",
"components.deviceMemory.duration",
"components.screenResolution.duration",
"components.hardwareConcurrency.duration",
"components.timezone.duration",
"components.sessionStorage.duration",
"components.localStorage.duration",
"components.indexedDB.duration",
"components.openDatabase.duration",
"components.cpuClass.duration",
"components.platform.duration",
"components.plugins.duration",
"components.canvas.duration",
"components.touchSupport.duration",
"components.vendor.duration",
"components.vendorFlavors.duration",
"components.cookiesEnabled.duration",
"components.colorGamut.duration",
"components.invertedColors.duration",
"components.forcedColors.duration",
"components.monochrome.duration",
"components.contrast.duration",
"components.reducedMotion.duration",
"components.hdr.duration",
"components.math.duration",
"components.videoCard.duration",
"components.pdfViewerEnabled.duration",
"components.architecture.duration",
"visitorId"]

class txt:
    RED='\033[0;31m'
    BLUE='\033[0;34m'
    PURPLE='\033[0;35m'
    PINK='\033[38;5;213m'
    ENDC = '\033[0m'

def load_json_data(file_path):
    with open(file_path) as f:
        data = json.load(f)
    return data
         
def create_tree_with_json(json_data, root, UUID):
    for key, value in json_data.items():
        if key in ignoredAttribute:
            pass
        else:
            current_node = root
            keys = key.split('.')
            for k in keys:
                found_node = None
                for child in current_node.children:
                    if child.name == k:
                        found_node = child
                        break
                if found_node:
                    current_node = found_node
                else:
                    current_node = Node(k, parent=current_node, constraints=["mandatory"], origin=[UUID])
            node = current_node
            for v in value:
                current_node = Node(v, parent=node, constraints=["mandatory"], origin=[UUID])

def compare_trees(initial_node, new_node):
    for child in initial_node.children:
        if not any(node.name == child.name for node in new_node.children):
            child.constraints=['optional']
        update_child = next((node for node in new_node.children if node.name == child.name), None)
        if update_child:
            compare_trees(child, update_child)
           
def add_missing_branches(initial_node, new_node, is_new_branch, UUID):
    for child in new_node.children:
        update_child = next((node for node in initial_node.children if node.name == child.name), None)
        if update_child is None:
            if is_new_branch:
                constraints = ['optional']
                update_child = Node(child.name, parent=initial_node, constraints=constraints, origin=[UUID])
                add_missing_branches(update_child, child, False, UUID)
            else:
                constraints = ['mandatory']
                update_child = Node(child.name, parent=initial_node, constraints=constraints, origin=[UUID])
                add_missing_branches(update_child, child, False, UUID)
        else:
           update_child.origin.append(UUID)
           add_missing_branches(update_child, child, True, UUID)

def check_xor(node):
    if not node.is_leaf and len(node.children) >= 2:
        if len(node.children) == 1:
            node.constraints = ["XOR"]
        elif len(node.children) > 1:
            if all(not child.is_leaf for child in node.children):
                node.constraints = ["OR"]
            else:
                node.constraints = ["XOR"]
        else:
            for child in node.children:
                child.constraints = ["optional"]

    for child in node.children:
        check_xor(child)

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

json_files = [file for file in os.listdir(folder_path) if file.endswith('.json')]
random.shuffle(json_files)
tree_root = False
current_files_number = 0

for file in json_files:
    current_files_number = current_files_number+1
    file_path = os.path.join(folder_path, file)
    data = load_json_data(file_path)
    UUID = list(data.keys())[0]
    data_ignoreUUID = next(iter(data.values()))
    print(f"[{current_files_number}/{len(json_files)}] {file} {UUID}")
    if tree_root:
        tree_root2 = Node("Root", constraints=None)
        create_tree_with_json(data_ignoreUUID, tree_root2, UUID)
        compare_trees(tree_root, tree_root2) 
        add_missing_branches(tree_root, tree_root2, True, UUID)

    else:
        tree_root = Node("Root", constraints=None)
        create_tree_with_json(data_ignoreUUID, tree_root, UUID)

check_xor(tree_root)
print_tree(tree_root)
with open(tree_pkl, 'wb') as file:
    pickle.dump(tree_root, file, pickle.HIGHEST_PROTOCOL)

