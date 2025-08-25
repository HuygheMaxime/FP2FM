#!/bin/bash

N=$1

if [ -z "$N" ]; then
    echo "Please provide the number of folders as an argument."
    exit 1
fi

for ((i=1; i<=N; i++)); do
    echo -ne "run $i \n" >> fingerprints/logs.log
    tmux new-window -n "tree_builder_$i" "bash -c '. bin/activate && python3 tree_builder_anytree.py fingerprints/$i fingerprints/tree$i'"
done
