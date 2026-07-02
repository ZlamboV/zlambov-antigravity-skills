#!/usr/bin/env python3
"""
Task Sizer Script for Subagent Orchestration
Usage: python3 task_sizer.py <path_to_file_1> <path_to_file_2> ...
"""

import os
import sys
import json

def analyze_file(filepath):
    if not os.path.exists(filepath):
        return {"error": f"File not found: {filepath}"}
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
    except Exception as e:
        return {"error": str(e)}
        
    line_count = len(lines)
    
    if line_count > 1000:
        return {
            "file": filepath,
            "lines": line_count,
            "recommendation": "SPAWN_SUBAGENT",
            "reason": "File exceeds 1000 lines. Context exhaustion risk is high. Spawn a research sub-agent."
        }
    else:
        return {
            "file": filepath,
            "lines": line_count,
            "recommendation": "PROCEED_INLINE",
            "reason": "File size is manageable."
        }

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python3 task_sizer.py <file1> <file2> ..."}))
        sys.exit(1)
        
    results = []
    total_files = len(sys.argv) - 1
    
    if total_files > 3:
        results.append({
            "global_recommendation": "SPAWN_PARALLEL_SUBAGENTS",
            "reason": f"Modification breadth ({total_files} files) exceeds 3 files. Spawn parallel sub-agents."
        })
        
    for filepath in sys.argv[1:]:
        results.append(analyze_file(filepath))
        
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
