#!/usr/bin/env python3
"""
Commit Validator Script for Git Micro-Commits
Usage: python3 commit_validator.py "commit message"
"""

import sys
import subprocess
import json

def get_staged_files():
    try:
        output = subprocess.check_output(['git', 'diff', '--cached', '--name-only'], text=True)
        files = [line.strip() for line in output.split('\n') if line.strip()]
        return files
    except subprocess.CalledProcessError:
        return []

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python3 commit_validator.py 'commit message'"}))
        sys.exit(1)
        
    commit_msg = sys.argv[1]
    
    staged_files = get_staged_files()
    if not staged_files:
        print(json.dumps({"error": "No files staged for commit."}))
        sys.exit(1)
        
    errors = []
    
    if len(staged_files) > 3:
        errors.append(f"Too many files changed ({len(staged_files)}). Maximum allowed is 3 to ensure atomicity.")
        
    if not commit_msg.endswith("[AI-Assisted]"):
        errors.append("Commit message missing '[AI-Assisted]' suffix.")
        
    valid_prefixes = ["feat", "fix", "docs", "style", "refactor", "test", "chore", "perf", "ci", "build", "revert"]
    has_valid_prefix = False
    for prefix in valid_prefixes:
        if commit_msg.startswith(f"{prefix}:") or commit_msg.startswith(f"{prefix}("):
            has_valid_prefix = True
            break
            
    if not has_valid_prefix:
        errors.append("Commit message must start with a valid conventional prefix (e.g., feat:, fix:, refactor:).")
        
    if errors:
        print(json.dumps({
            "status": "BLOCKED",
            "errors": errors,
            "staged_files": staged_files
        }, indent=2))
        sys.exit(1)
    else:
        print(json.dumps({
            "status": "APPROVED",
            "message": "Commit is valid according to git-micro-commits rules."
        }, indent=2))

if __name__ == "__main__":
    main()
