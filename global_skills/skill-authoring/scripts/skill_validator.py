#!/usr/bin/env python3
"""
Skill Validator Script
Usage: python3 skill_validator.py <path_to_skill_directory>
"""

import sys
import os
import json

def validate_skill(directory):
    if not os.path.isdir(directory):
        return {"status": "BLOCKED", "errors": [f"Directory not found: {directory}"]}
        
    skill_file = os.path.join(directory, "SKILL.md")
    if not os.path.isfile(skill_file):
        return {"status": "BLOCKED", "errors": ["Missing mandatory SKILL.md file."]}
        
    errors = []
    
    with open(skill_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    if not content.startswith("---"):
        errors.append("SKILL.md must start with YAML frontmatter (---).")
    else:
        parts = content.split("---")
        if len(parts) < 3:
            errors.append("Malformed YAML frontmatter. Must be enclosed by ---.")
        else:
            frontmatter = parts[1]
            if "\nname:" not in frontmatter and not frontmatter.startswith("name:"):
                errors.append("YAML frontmatter missing 'name:' field.")
            if "\ndescription:" not in frontmatter and not frontmatter.startswith("description:"):
                errors.append("YAML frontmatter missing 'description:' field.")
                
    if errors:
        return {"status": "BLOCKED", "errors": errors}
    else:
        return {"status": "APPROVED", "message": "Skill structure and YAML frontmatter are valid."}

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"status": "BLOCKED", "errors": ["Usage: python3 skill_validator.py <directory>"]}))
        sys.exit(1)
        
    target_dir = sys.argv[1]
    result = validate_skill(target_dir)
    print(json.dumps(result, indent=2))
    
    if result["status"] == "BLOCKED":
        sys.exit(1)

if __name__ == "__main__":
    main()
