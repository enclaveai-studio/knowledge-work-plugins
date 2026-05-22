#!/usr/bin/env python3
import os
import subprocess

base_dir = "/home/thiago/knowledge-work-plugins"
agy_bin = "/home/thiago/.local/bin/agy"

success_count = 0
failed_count = 0

for root, dirs, files in os.walk(base_dir):
    dirs[:] = [d for d in dirs if not d.startswith('.') and d not in {'agy_plugins', 'skills', 'reference', 'commands', 'settings', 'agents', 'node_modules'}]
    
    if os.path.exists(os.path.join(root, '.claude-plugin')) or os.path.exists(os.path.join(root, 'skills')):
        plugin_name = os.path.basename(root)
        print(f"Importing {plugin_name} from {root}...")
        
        res = subprocess.run([agy_bin, "plugin", "import", root], capture_output=True, text=True)
        if res.returncode == 0:
            print(f"  [Success] Imported {plugin_name}")
            success_count += 1
        else:
            print(f"  [Failed] Failed to import {plugin_name}: {res.stderr.strip()}")
            failed_count += 1

print(f"\nDone! Imported {success_count} plugins successfully. {failed_count} failed.")
