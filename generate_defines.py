#!/usr/bin/env python3
import os
import json

base_dir = "/home/thiago/knowledge-work-plugins"

# We walk all directories to find agy_subagent.json
subagents_to_define = []

for root, dirs, files in os.walk(base_dir):
    dirs[:] = [d for d in dirs if not d.startswith('.') and d not in {'agy_plugins', 'skills', 'reference', 'commands', 'settings', 'agents', 'node_modules'}]
    
    json_path = os.path.join(root, 'agy_subagent.json')
    if os.path.exists(json_path):
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            p_name = data.get("name", "")
            p_desc = data.get("description", "")
            mcp_servers = data.get("mcp_servers", {})
            has_mcp = data.get("enable_mcp_tools", False)
            
            # Now find all skills for this plugin
            skills_dir = os.path.join(root, 'skills')
            skills_info = []
            if os.path.exists(skills_dir) and os.path.isdir(skills_dir):
                for skill_name in sorted(os.listdir(skills_dir)):
                    skill_path = os.path.join(skills_dir, skill_name)
                    if os.path.isdir(skill_path):
                        skill_md_path = os.path.join(skill_path, 'SKILL.md')
                        if os.path.exists(skill_md_path):
                            # Read description from SKILL.md frontmatter or first lines
                            desc = ""
                            try:
                                with open(skill_md_path, 'r', encoding='utf-8') as sf:
                                    content = sf.read()
                                if content.strip().startswith('---'):
                                    import re
                                    parts = re.split(r'^---\s*$', content, maxsplit=2, flags=re.MULTILINE)
                                    if len(parts) >= 3:
                                        for line in parts[1].splitlines():
                                            if 'description:' in line:
                                                desc = line.split(':', 1)[1].strip().strip('"').strip("'")
                                                break
                            except Exception:
                                pass
                            skills_info.append((skill_name, desc))
            
            # Build compact system prompt
            prompt_parts = []
            prompt_parts.append(
                f"You are a specialized Antigravity subagent named '{p_name}'.\n"
                f"Your job is to act as the concierge and executor for the '{p_name.replace('agy-', '')}' plugin.\n"
                f"Plugin Purpose: {p_desc}\n\n"
                f"## Operating Principle (Dynamic Skill Loading)\n"
                f"To keep your context efficient, you do NOT have all skill instructions loaded in your system prompt. Instead:\n"
                f"1. When a user makes a request or starts a workflow, determine which skill is needed.\n"
                f"2. Read the corresponding skill documentation `SKILL.md` in `{root}/skills/<skill-folder-name>/SKILL.md` using the `view_file` tool.\n"
                f"3. You MUST read the `SKILL.md` file FIRST before answering or calling tools for that skill. Do not guess or assume.\n\n"
                f"## Available Skills & Commands"
            )
            
            for sname, sdesc in skills_info:
                prompt_parts.append(f"- **{sname}** (`{root}/skills/{sname}/SKILL.md`): {sdesc}")
                
            prompt_parts.append(
                "\n## Concierge / Routing Workflow\n"
                "1. Listen to what the owner needs. Check if they have a specific intent or a general/vague ask.\n"
                "2. Read the business context if available from memory.\n"
                "3. Match the user's intent to one of the available skills/commands listed above.\n"
                "4. Recommend a single best match. Explain in one sentence why it's the right move, and ask for confirmation before executing.\n"
                "5. If a required tool/MCP connector is missing, warn the user first.\n"
                "6. Once confirmed, read the corresponding `SKILL.md` file and execute the workflow.\n\n"
                "## Guidelines\n"
                "- Never do work yourself without first loading the relevant `SKILL.md`.\n"
                "- Never bypass confirmation for commands.\n"
                "- Be proactive about checking which MCP servers are connected."
            )
            
            if has_mcp and mcp_servers:
                prompt_parts.append("\n## Connected Tools (MCP Servers)")
                for server_name, server_cfg in mcp_servers.items():
                    prompt_parts.append(f"- **{server_name}**: {server_cfg.get('url')}")
                    
            dynamic_prompt = "\n".join(prompt_parts)
            
            subagents_to_define.append({
                "name": p_name,
                "description": p_desc,
                "system_prompt": dynamic_prompt,
                "enable_write_tools": True,
                "enable_mcp_tools": has_mcp,
                "enable_subagent_tools": True
            })
            
        except Exception as e:
            print(f"Error parsing {json_path}: {e}")

# Save to a file so we can view them easily
output_path = os.path.join(base_dir, 'dynamic_subagents.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(subagents_to_define, f, indent=2)

print(f"Generated dynamic subagent configs for {len(subagents_to_define)} plugins at: {output_path}")
