#!/usr/bin/env python3
import os
import json
import re
import argparse

def parse_frontmatter(content):
    """
    Parses simple YAML frontmatter delimited by '---' at the start of a file.
    Returns a tuple of (metadata_dict, remaining_content).
    """
    metadata = {}
    remaining_content = content
    
    # Check if content starts with frontmatter delimiter
    if content.strip().startswith('---'):
        parts = re.split(r'^---\s*$', content, maxsplit=2, flags=re.MULTILINE)
        if len(parts) >= 3:
            frontmatter_text = parts[1]
            remaining_content = parts[2].strip()
            
            # Simple YAML-like line parser
            for line in frontmatter_text.splitlines():
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if ':' in line:
                    key, val = line.split(':', 1)
                    key = key.strip()
                    val = val.strip().strip('"').strip("'")
                    metadata[key] = val
                    
    return metadata, remaining_content

def process_plugin(plugin_dir):
    """
    Processes a single Claude plugin folder and outputs agy_subagent.json and agy_subagent.md.
    """
    plugin_name = os.path.basename(plugin_dir)
    print(f"Processing plugin: {plugin_name}...")
    
    plugin_json_path = os.path.join(plugin_dir, '.claude-plugin', 'plugin.json')
    if not os.path.exists(plugin_json_path):
        # Fall back to root folder plugin.json if it exists
        plugin_json_path = os.path.join(plugin_dir, 'plugin.json')
        if not os.path.exists(plugin_json_path):
            print(f"  [Warning] No plugin.json found for {plugin_name}. Skipping.")
            return False
            
    try:
        with open(plugin_json_path, 'r', encoding='utf-8') as f:
            plugin_meta = json.load(f)
    except Exception as e:
        print(f"  [Error] Failed to read {plugin_json_path}: {e}")
        return False
        
    p_name = plugin_meta.get('name', plugin_name)
    p_desc = plugin_meta.get('description', '')
    
    # 1. Parse MCP connections
    has_mcp = False
    mcp_servers = {}
    mcp_json_path = os.path.join(plugin_dir, '.mcp.json')
    if os.path.exists(mcp_json_path):
        try:
            with open(mcp_json_path, 'r', encoding='utf-8') as f:
                mcp_data = json.load(f)
                mcp_servers = mcp_data.get('mcpServers', {})
                if mcp_servers:
                    has_mcp = True
        except Exception as e:
            print(f"  [Warning] Failed to read {mcp_json_path}: {e}")
            
    # 2. Collect Skills
    skills_dir = os.path.join(plugin_dir, 'skills')
    skills_list = []
    
    if os.path.exists(skills_dir) and os.path.isdir(skills_dir):
        # Loop through subdirectories of skills/
        for skill_item in sorted(os.listdir(skills_dir)):
            skill_path = os.path.join(skills_dir, skill_item)
            if os.path.isdir(skill_path):
                skill_md_path = os.path.join(skill_path, 'SKILL.md')
                if os.path.exists(skill_md_path):
                    try:
                        with open(skill_md_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                        
                        meta, body = parse_frontmatter(content)
                        skill_name = meta.get('name', skill_item)
                        skill_desc = meta.get('description', '')
                        
                        skills_list.append({
                            'name': skill_name,
                            'description': skill_desc,
                            'body': body,
                            'metadata': meta
                        })
                    except Exception as e:
                        print(f"  [Warning] Failed to read skill {skill_item}: {e}")
                        
    # 3. Assemble System Prompt
    system_prompt_parts = []
    system_prompt_parts.append(
        f"You are a specialized Antigravity subagent for the '{p_name}' plugin.\n"
        f"Plugin Purpose: {p_desc}\n\n"
        "Adopt all instructions, rules, workflows, and conventions defined below."
    )
    
    if skills_list:
        system_prompt_parts.append("## Core Skills and Workflows\n")
        for skill in skills_list:
            system_prompt_parts.append(
                f"### Skill: {skill['name']}\n"
                f"Description: {skill['description']}\n\n"
                f"{skill['body']}\n"
                "----------------------------------------"
            )
            
    # 4. Include MCP connections documentation in system prompt
    if has_mcp:
        system_prompt_parts.append("## Connected Tools (MCP Servers)\n")
        system_prompt_parts.append("You have access to the following MCP server configurations:")
        for server_name, server_cfg in mcp_servers.items():
            system_prompt_parts.append(f"- **{server_name}**: Type: {server_cfg.get('type')}, URL: {server_cfg.get('url')}")
            
    compiled_system_prompt = "\n\n".join(system_prompt_parts)
    
    # 5. Build agy JSON config
    agy_json = {
        "name": f"agy-{p_name}",
        "description": p_desc,
        "system_prompt": compiled_system_prompt,
        "enable_write_tools": True,
        "enable_mcp_tools": has_mcp,
        "enable_subagent_tools": True,
        "mcp_servers": mcp_servers
    }
    
    # 6. Save JSON config
    out_json_path = os.path.join(plugin_dir, 'agy_subagent.json')
    try:
        with open(out_json_path, 'w', encoding='utf-8') as f:
            json.dump(agy_json, f, indent=2)
        print(f"  [Success] Wrote JSON config to: {out_json_path}")
    except Exception as e:
        print(f"  [Error] Failed to write JSON config: {e}")
        return False
        
    # 7. Save Markdown documentation
    out_md_path = os.path.join(plugin_dir, 'agy_subagent.md')
    md_content = (
        f"# Antigravity Subagent Adapter: {p_name.capitalize()}\n\n"
        f"This file documents the adapted subagent generated for **Antigravity (agy)** from the Claude plugin.\n\n"
        f"## Subagent Definition\n"
        f"- **Name:** `agy-{p_name}`\n"
        f"- **Description:** {p_desc}\n"
        f"- **Tool Profile:** Write Tools: `true` | MCP Tools: `{has_mcp}` | Subagent Tools: `true`\n\n"
        f"## How to Instantiate in Antigravity\n"
        f"Invoke `define_subagent` using the contents of `agy_subagent.json` or call the agent with the compiled system prompt:\n\n"
        f"```json\n"
        f"{{\n"
        f"  \"name\": \"agy-{p_name}\",\n"
        f"  \"description\": \"{p_desc}\",\n"
        f"  \"enable_write_tools\": true,\n"
        f"  \"enable_mcp_tools\": {str(has_mcp).lower()},\n"
        f"  \"enable_subagent_tools\": true,\n"
        f"  \"system_prompt\": \"[Compiled prompt from agy_subagent.json]\"\n"
        f"}}\n"
        f"```\n\n"
        f"## Included Skills\n"
    )
    
    for skill in skills_list:
        md_content += f"- **{skill['name']}:** {skill['description']}\n"
        
    if has_mcp:
        md_content += "\n## Required MCP Connections\n"
        for server_name, server_cfg in mcp_servers.items():
            md_content += f"- `{server_name}` (URL: {server_cfg.get('url')})\n"
            
    try:
        with open(out_md_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"  [Success] Wrote Markdown documentation to: {out_md_path}")
    except Exception as e:
        print(f"  [Error] Failed to write Markdown docs: {e}")
        return False
        
    return True

def main():
    parser = argparse.ArgumentParser(description="Adapt Claude knowledge-work-plugins for Antigravity.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--plugin', type=str, help="Name of specific plugin to adapt (e.g. productivity)")
    group.add_argument('--all', action='store_true', help="Adapt all plugins in current repository")
    
    args = parser.parse_args()
    
    # Root directory is the directory of this script or current working directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    if args.plugin:
        plugin_path = os.path.join(base_dir, args.plugin)
        if not os.path.exists(plugin_path) or not os.path.isdir(plugin_path):
            print(f"[Error] Plugin directory '{args.plugin}' not found.")
            return
        process_plugin(plugin_path)
    elif args.all:
        print("Adapting all plugins...")
        success_count = 0
        total_count = 0
        for root, dirs, files in os.walk(base_dir):
            # Prune directory walk to exclude hidden and sub-component folders
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in {'agy_plugins', 'skills', 'reference', 'commands', 'settings', 'agents', 'node_modules'}]
            
            if os.path.exists(os.path.join(root, '.claude-plugin')) or os.path.exists(os.path.join(root, 'skills')):
                total_count += 1
                if process_plugin(root):
                    success_count += 1
        print(f"\nDone! Successfully adapted {success_count}/{total_count} plugins.")

if __name__ == "__main__":
    main()
