#!/usr/bin/env python3
"""Adapt Claude knowledge-work plugins into Codex skill packages."""

import argparse
import json
import os
import re
import shutil
from pathlib import Path


SKIP_DIRS = {
    ".git",
    ".github",
    ".claude-plugin",
    "codex_skills",
    "skills",
    "reference",
    "references",
    "commands",
    "settings",
    "agents",
    "node_modules",
}


def parse_frontmatter(content):
    metadata = {}
    remaining_content = content

    if content.strip().startswith("---"):
        parts = re.split(r"^---\s*$", content, maxsplit=2, flags=re.MULTILINE)
        if len(parts) >= 3:
            remaining_content = parts[2].strip()
            for line in parts[1].splitlines():
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                metadata[key.strip()] = value.strip().strip('"').strip("'")

    return metadata, remaining_content


def frontmatter_for(path):
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return {}, ""
    return parse_frontmatter(content)


def slugify(value):
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "plugin"


def copy_tree_contents(src, dest):
    if not src.exists():
        return
    dest.mkdir(parents=True, exist_ok=True)
    for child in sorted(src.iterdir()):
        target = dest / child.name
        if child.is_dir():
            if child.name.startswith("."):
                continue
            shutil.copytree(child, target, dirs_exist_ok=True)
        elif child.is_file():
            shutil.copy2(child, target)


def load_plugin_meta(plugin_dir):
    plugin_json = plugin_dir / ".claude-plugin" / "plugin.json"
    if not plugin_json.exists():
        plugin_json = plugin_dir / "plugin.json"
    if not plugin_json.exists():
        return None
    return json.loads(plugin_json.read_text(encoding="utf-8"))


def load_mcp_servers(plugin_dir):
    mcp_json = plugin_dir / ".mcp.json"
    if not mcp_json.exists():
        return {}
    try:
        data = json.loads(mcp_json.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data.get("mcpServers", {})


def discover_plugin_dirs(base_dir):
    plugins = []
    for root, dirs, _files in os.walk(base_dir):
        root_path = Path(root)
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        if load_plugin_meta(root_path):
            plugins.append(root_path)
            dirs[:] = []
    return sorted(plugins)


def discover_skills(plugin_dir):
    skills_dir = plugin_dir / "skills"
    skills = []
    if not skills_dir.exists():
        return skills

    for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            continue
        metadata, _body = frontmatter_for(skill_file)
        skills.append(
            {
                "slug": skill_dir.name,
                "name": metadata.get("name", skill_dir.name),
                "description": metadata.get("description", ""),
                "path": f"references/skills/{skill_dir.name}/SKILL.md",
            }
        )
    return skills


def discover_commands(plugin_dir):
    commands_dir = plugin_dir / "commands"
    commands = []
    if not commands_dir.exists():
        return commands

    for command_file in sorted(commands_dir.glob("*.md")):
        metadata, _body = frontmatter_for(command_file)
        commands.append(
            {
                "name": metadata.get("name", command_file.stem),
                "description": metadata.get("description", ""),
                "path": f"references/commands/{command_file.name}",
            }
        )
    return commands


def write_skill_md(dest_dir, skill_name, plugin_meta, skills, commands, mcp_servers):
    description = plugin_meta.get("description", "")
    trigger_desc = (
        f"Use when the user asks for {plugin_meta.get('name', skill_name)}-style "
        "knowledge work, role workflows, operating playbooks, or plugin-derived "
        "processes from Anthropic knowledge-work plugins."
    )

    lines = [
        "---",
        f"name: {skill_name}",
        f"description: {description} {trigger_desc}".strip(),
        "metadata:",
        f"  short-description: {description[:90].replace(':', '-')}",
        "---",
        "",
        f"# {plugin_meta.get('name', skill_name).replace('-', ' ').title()}",
        "",
        "This skill adapts a Claude Cowork knowledge-work plugin for Codex.",
        "Use it as domain guidance, not as a separate agent runtime.",
        "",
        "## Workflow",
        "",
        "1. Identify which bundled workflow or command matches the user's request.",
        "2. Read only the relevant reference file before acting.",
        "3. Use available Codex tools and connected MCP apps where they exist in the current session.",
        "4. If a referenced Claude connector is unavailable in Codex, ask for pasted context or use repo/local context instead.",
        "5. Preserve the original workflow's output shape when it is useful, but adapt wording and actions to Codex conventions.",
        "",
        "## Source Plugin",
        "",
        f"- Name: `{plugin_meta.get('name', skill_name)}`",
        f"- Version: `{plugin_meta.get('version', 'unknown')}`",
        f"- Description: {description}",
        "",
    ]

    if skills:
        lines.extend(["## Bundled Workflows", ""])
        for skill in skills:
            suffix = f": {skill['description'].rstrip('.')}" if skill["description"] else ""
            lines.append(f"- `{skill['name']}`{suffix}. Read `{skill['path']}` when this workflow is relevant.")
        lines.append("")

    if commands:
        lines.extend(["## Bundled Commands", ""])
        for command in commands:
            suffix = f": {command['description'].rstrip('.')}" if command["description"] else ""
            lines.append(f"- `{command['name']}`{suffix}. Read `{command['path']}` when the user asks for this command.")
        lines.append("")

    if mcp_servers:
        lines.extend(
            [
                "## Connector Notes",
                "",
                "The source plugin declares MCP connectors in `references/mcp.json`.",
                "These are not automatically installed into Codex. Use currently available tools first; otherwise explain the missing connector and request exported or pasted context.",
                "",
                "Declared connectors:",
            ]
        )
        for server_name, config in sorted(mcp_servers.items()):
            url = config.get("url") or "no URL specified"
            lines.append(f"- `{server_name}`: {config.get('type', 'unknown')} ({url})")
        lines.append("")

    if (dest_dir / "references" / "CONNECTORS.md").exists():
        lines.extend(
            [
                "For connector setup and semantics, read `references/CONNECTORS.md` when needed.",
                "",
            ]
        )

    lines.extend(
        [
            "## Safety And Adaptation Rules",
            "",
            "- Do not claim access to tools, SaaS data, email, calendar, CRM, warehouse, or documents unless the current Codex session actually exposes that access.",
            "- Do not invent account, customer, financial, legal, medical, or HR facts. Ask for source material or clearly label assumptions.",
            "- Keep user data and client data scoped to the active task.",
            "- For external-facing deliverables, separate sourced facts from recommendations.",
            "- For financial, legal, HR, security, healthcare, or regulated content, treat the workflow as analysis support unless the user has provided authoritative policy and approval context.",
            "",
        ]
    )

    (dest_dir / "SKILL.md").write_text("\n".join(lines), encoding="utf-8")


def write_openai_yaml(dest_dir, display_name, description):
    agents_dir = dest_dir / "agents"
    agents_dir.mkdir(parents=True, exist_ok=True)
    content = "\n".join(
        [
            f"display_name: {display_name}",
            f"short_description: {description[:120].replace(':', '-')}",
            f"default_prompt: Use the {display_name} skill to help with this workflow.",
            "",
        ]
    )
    (agents_dir / "openai.yaml").write_text(content, encoding="utf-8")


def adapt_plugin(plugin_dir, output_dir):
    plugin_meta = load_plugin_meta(plugin_dir)
    if not plugin_meta:
        print(f"[skip] {plugin_dir}: no plugin manifest")
        return False

    plugin_slug = slugify(plugin_meta.get("name", plugin_dir.name))
    skill_name = f"cowork-{plugin_slug}"
    dest_dir = output_dir / skill_name

    if dest_dir.exists():
        shutil.rmtree(dest_dir)

    references_dir = dest_dir / "references"
    references_dir.mkdir(parents=True, exist_ok=True)

    copy_tree_contents(plugin_dir / "skills", references_dir / "skills")
    copy_tree_contents(plugin_dir / "commands", references_dir / "commands")

    for filename in ("README.md", "CONNECTORS.md", "LICENSE"):
        source = plugin_dir / filename
        if source.exists():
            shutil.copy2(source, references_dir / filename)

    mcp_servers = load_mcp_servers(plugin_dir)
    if (plugin_dir / ".mcp.json").exists():
        shutil.copy2(plugin_dir / ".mcp.json", references_dir / "mcp.json")

    skills = discover_skills(plugin_dir)
    commands = discover_commands(plugin_dir)
    write_skill_md(dest_dir, skill_name, plugin_meta, skills, commands, mcp_servers)
    write_openai_yaml(dest_dir, plugin_meta.get("name", skill_name).replace("-", " ").title(), plugin_meta.get("description", ""))

    print(f"[ok] {plugin_dir.relative_to(plugin_dir.parents[0])} -> {dest_dir}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Adapt Claude knowledge-work plugins into Codex skills.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--plugin", help="Plugin directory name or path to adapt")
    group.add_argument("--all", action="store_true", help="Adapt all plugins")
    parser.add_argument("--output", default="codex_skills", help="Output directory for generated Codex skills")
    args = parser.parse_args()

    base_dir = Path(__file__).resolve().parent
    output_dir = (base_dir / args.output).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    if args.plugin:
        plugin_dir = Path(args.plugin)
        if not plugin_dir.is_absolute():
            plugin_dir = base_dir / plugin_dir
        if not plugin_dir.exists():
            raise SystemExit(f"Plugin not found: {plugin_dir}")
        success = adapt_plugin(plugin_dir, output_dir)
        raise SystemExit(0 if success else 1)

    plugins = discover_plugin_dirs(base_dir)
    success_count = 0
    for plugin_dir in plugins:
        if adapt_plugin(plugin_dir, output_dir):
            success_count += 1

    print(f"Done. Adapted {success_count}/{len(plugins)} plugins into {output_dir}")


if __name__ == "__main__":
    main()
