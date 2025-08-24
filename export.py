# export.py
# ---------------------------------------------------------------
# IdeaVault – Export Utilities
#
# Purpose:
#   Clean, human-written helper functions to export your saved ideas
#   from ideas.json into Markdown or plain text files. This module
#   avoids crashes by handling missing files, empty data, and bad
#   paths gracefully. No external libraries required.
#
# How to use (from other modules, e.g., main.py):
#   from export import export_all_markdown, export_all_text
#   ok, msg, path = export_all_markdown()   # exports all ideas
#   print(msg)
#
#   You can also export favorites only, or export by a tag:
#   export_favorites_text()
#   export_by_tag_markdown("startup")
#
# Data assumptions (flexible, but recommended):
#   ideas.json -> {
#       "ideas": [
#           {
#               "id": "2024-08-23-001",
#               "title": "Smart Campus Map",
#               "description": "AR-based indoor navigation for college buildings.",
#               "tags": ["project", "startup", "college"],
#               "favorite": true,
#               "created_at": "2024-08-23T10:11:12",
#               "updated_at": "2024-08-23T10:11:12"
#           },
#           ...
#       ]
#   }
# ---------------------------------------------------------------

from __future__ import annotations

import json
import os
from datetime import datetime
from typing import Any, Dict, List, Tuple, Optional

# ----------------------------- #
# Internal helpers (safe, tiny) #
# ----------------------------- #

DEFAULT_DB_PATH = "ideas.json"
DEFAULT_EXPORT_DIR = "exports"


def _now_stamp() -> str:
    """Return a short timestamp for filenames."""
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def _ensure_dir(path: str) -> None:
    """Create directory if it does not exist."""
    try:
        os.makedirs(path, exist_ok=True)
    except Exception:
        # If this fails, the write call will raise again with a clearer error.
        pass


def _load_db(db_path: str = DEFAULT_DB_PATH) -> Tuple[bool, str, Dict[str, Any]]:
    """
    Load the ideas database. Returns (ok, message, data).
    Never throws to the caller; we surface errors as (ok=False, msg, {}).
    """
    if not os.path.exists(db_path):
        return False, f"Database file not found: {db_path}", {}

    try:
        with open(db_path, "r", encoding="utf-8") as f:
            raw = f.read().strip()
            if not raw:
                return False, "Database file is empty.", {}
            data = json.loads(raw)
            if not isinstance(data, dict) or "ideas" not in data:
                return False, "Invalid database format (missing 'ideas' key).", {}
            if not isinstance(data["ideas"], list):
                return False, "Invalid database format ('ideas' must be a list).", {}
            return True, "Database loaded.", data
    except json.JSONDecodeError as e:
        return False, f"JSON decode error: {e}", {}
    except Exception as e:
        return False, f"Failed to read database: {e}", {}


def _normalize_idea(idea: Dict[str, Any]) -> Dict[str, Any]:
    """
    Make sure all expected fields exist, without being strict.
    This keeps exporting robust even if some keys are missing.
    """
    return {
        "id": str(idea.get("id", "")) or "",
        "title": str(idea.get("title", "Untitled Idea")),
        "description": str(idea.get("description", "")).strip(),
        "tags": list(idea.get("tags", [])) if isinstance(idea.get("tags", []), list) else [],
        "favorite": bool(idea.get("favorite", False)),
        "created_at": str(idea.get("created_at", "")),
        "updated_at": str(idea.get("updated_at", "")),
    }


def _format_markdown(ideas: List[Dict[str, Any]], heading: str) -> str:
    """
    Build a clean Markdown string for the given list of ideas.
    """
    lines: List[str] = []
    lines.append(f"# {heading}")
    lines.append("")
    lines.append(f"_Exported on: {datetime.now().isoformat(timespec='seconds')}_")
    lines.append("")
    if not ideas:
        lines.append("> No ideas to export.")
        return "\n".join(lines)

    for idx, raw in enumerate(ideas, 1):
        i = _normalize_idea(raw)
        lines.append(f"## {idx}. {i['title']}")
        meta_bits = []
        if i["id"]:
            meta_bits.append(f"**ID:** `{i['id']}`")
        if i["created_at"]:
            meta_bits.append(f"**Created:** {i['created_at']}")
        if i["updated_at"]:
            meta_bits.append(f"**Updated:** {i['updated_at']}")
        if i["tags"]:
            meta_bits.append(f"**Tags:** {', '.join(i['tags'])}")
        if i["favorite"]:
            meta_bits.append("**Favorite:** ⭐")

        if meta_bits:
            lines.append(" - " + " | ".join(meta_bits))

        if i["description"]:
            lines.append("")
            lines.append(i["description"])
            lines.append("")
        else:
            lines.append("")
            lines.append("_No description provided._")
            lines.append("")

        lines.append("---")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def _format_text(ideas: List[Dict[str, Any]], heading: str) -> str:
    """
    Build a simple plain-text export for the given ideas.
    """
    lines: List[str] = []
    lines.append(heading.upper())
    lines.append("=" * len(heading))
    lines.append(f"Exported on: {datetime.now().isoformat(timespec='seconds')}")
    lines.append("")

    if not ideas:
        lines.append("No ideas to export.")
        return "\n".join(lines)

    for idx, raw in enumerate(ideas, 1):
        i = _normalize_idea(raw)
        lines.append(f"{idx}. {i['title']}")
        if i["id"]:
            lines.append(f"   ID: {i['id']}")
        if i["created_at"]:
            lines.append(f"   Created: {i['created_at']}")
        if i["updated_at"]:
            lines.append(f"   Updated: {i['updated_at']}")
        if i["tags"]:
            lines.append(f"   Tags: {', '.join(i['tags'])}")
        if i["favorite"]:
            lines.append(f"   Favorite: Yes")

        desc = i["description"] or "(No description)"
        # Indent description for readability
        for line in desc.splitlines():
            lines.append(f"   {line}")
        lines.append("-" * 40)

    return "\n".join(lines).rstrip() + "\n"


def _safe_write(path: str, content: str) -> Tuple[bool, str]:
    """
    Atomically-ish write content to a file. We first write to a temp file,
    then rename it. This reduces the chance of ending up with a partial file.
    """
    try:
        folder = os.path.dirname(path)
        if folder:
            _ensure_dir(folder)

        tmp = f"{path}.tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        os.replace(tmp, path)
        return True, f"Exported to: {path}"
    except Exception as e:
        return False, f"Failed to write export file: {e}"


def _pick_filename(prefix: str, ext: str, export_dir: str = DEFAULT_EXPORT_DIR) -> str:
    """
    Create a clean filename like: exports/ideas-all-YYYYMMDD-HHMMSS.md
    """
    _ensure_dir(export_dir)
    stamp = _now_stamp()
    fname = f"{prefix}-{stamp}.{ext.lstrip('.')}"
    return os.path.join(export_dir, fname)


# --------------------------------- #
# Public API – what other files use #
# --------------------------------- #

def export_all_markdown(
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export ALL ideas to a Markdown file.
    Returns (ok, message, file_path | None).
    """
    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    ideas = data.get("ideas", [])
    content = _format_markdown(ideas, heading="IdeaVault – All Ideas")
    out = filename or _pick_filename("ideas-all", "md", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


def export_all_text(
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export ALL ideas to a plain text file.
    """
    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    ideas = data.get("ideas", [])
    content = _format_text(ideas, heading="IdeaVault – All Ideas")
    out = filename or _pick_filename("ideas-all", "txt", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


def export_favorites_markdown(
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export only favorite ideas to Markdown.
    """
    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    ideas = [i for i in data.get("ideas", []) if bool(i.get("favorite", False))]
    content = _format_markdown(ideas, heading="IdeaVault – Favorite Ideas")
    out = filename or _pick_filename("ideas-favorites", "md", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


def export_favorites_text(
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export only favorite ideas to plain text.
    """
    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    ideas = [i for i in data.get("ideas", []) if bool(i.get("favorite", False))]
    content = _format_text(ideas, heading="IdeaVault – Favorite Ideas")
    out = filename or _pick_filename("ideas-favorites", "txt", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


def export_by_tag_markdown(
    tag: str,
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export ideas that contain a given tag (case-insensitive) to Markdown.
    """
    if not tag or not isinstance(tag, str):
        return False, "Please provide a valid tag.", None

    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    t = tag.strip().lower()
    ideas = [
        i for i in data.get("ideas", [])
        if any(str(x).lower() == t for x in (i.get("tags") or []))
    ]
    content = _format_markdown(ideas, heading=f"IdeaVault – Ideas tagged '{tag}'")
    safe_tag = "".join(ch if ch.isalnum() else "-" for ch in tag.strip().lower()) or "tag"
    out = filename or _pick_filename(f"ideas-tag-{safe_tag}", "md", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


def export_by_tag_text(
    tag: str,
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export ideas that contain a given tag (case-insensitive) to plain text.
    """
    if not tag or not isinstance(tag, str):
        return False, "Please provide a valid tag.", None

    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    t = tag.strip().lower()
    ideas = [
        i for i in data.get("ideas", [])
        if any(str(x).lower() == t for x in (i.get("tags") or []))
    ]
    content = _format_text(ideas, heading=f"IdeaVault – Ideas tagged '{tag}'")
    safe_tag = "".join(ch if ch.isalnum() else "-" for ch in tag.strip().lower()) or "tag"
    out = filename or _pick_filename(f"ideas-tag-{safe_tag}", "txt", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


def export_single_markdown(
    idea_id: str,
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export a single idea (by its 'id') to Markdown.
    """
    if not idea_id:
        return False, "Please provide a valid idea ID.", None

    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    found = None
    for i in data.get("ideas", []):
        if str(i.get("id", "")).strip() == str(idea_id).strip():
            found = i
            break

    if not found:
        return False, f"Idea not found for ID: {idea_id}", None

    content = _format_markdown([found], heading=f"IdeaVault – Idea {idea_id}")
    out = filename or _pick_filename(f"idea-{idea_id}", "md", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


def export_single_text(
    idea_id: str,
    db_path: str = DEFAULT_DB_PATH,
    export_dir: str = DEFAULT_EXPORT_DIR,
    filename: Optional[str] = None,
) -> Tuple[bool, str, Optional[str]]:
    """
    Export a single idea (by its 'id') to plain text.
    """
    if not idea_id:
        return False, "Please provide a valid idea ID.", None

    ok, msg, data = _load_db(db_path)
    if not ok:
        return False, msg, None

    found = None
    for i in data.get("ideas", []):
        if str(i.get("id", "")).strip() == str(idea_id).strip():
            found = i
            break

    if not found:
        return False, f"Idea not found for ID: {idea_id}", None

    content = _format_text([found], heading=f"IdeaVault – Idea {idea_id}")
    out = filename or _pick_filename(f"idea-{idea_id}", "txt", export_dir)
    ok, wmsg = _safe_write(out, content)
    return ok, wmsg, (out if ok else None)


# Optional: small convenience for quick manual runs (does nothing harmful).
if __name__ == "__main__":
    # This block lets you run: `python export.py` to export all ideas to Markdown.
    ok, msg, path = export_all_markdown()
    print(msg)
    if ok and path:
        print(f"Open the file to view your export: {path}")
