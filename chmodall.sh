#!/usr/bin/env bash

for file in ./*.sh ./*.exp; do
    if [ -f "$file" ]; then
        echo "Making $file executable"
        chmod +x "$file"
    fi
done

