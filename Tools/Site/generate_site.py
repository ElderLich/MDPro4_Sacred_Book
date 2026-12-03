#!/usr/bin/env python3
"""Assemble the public Sacred Book VitePress site."""

from __future__ import annotations

import json
import re
import shutil
import sqlite3
from bisect import bisect_right
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

if __package__:
    from .generate_card_catalog import write_card_catalogs
else:
    from generate_card_catalog import write_card_catalogs


WORKSPACE = Path(__file__).resolve().parents[2]
DOCS_DIR = WORKSPACE / "docs"
GENERATED_DIR = WORKSPACE / "Generated" / "FunctionDocs"
SCRIPTS_DIR = WORKSPACE / "Scripts"
CARDS_DB = WORKSPACE / "cards.cdb"
RUSH_SCRIPTS_DIR = WORKSPACE / "Rush" / "Scripts"
RUSH_CARDS_DB = WORKSPACE / "rush_cards.cdb"
RUSH_TUTORIAL_IDS = {120105006, 120150002, 120150001, 120102001, 120280030, 120280031}
EXAMPLE_LIMIT = 96
USAGE_TABLE_LIMIT = 24
USAGE_SNIPPET_LIMIT = 3
USAGE_SNIPPET_CONTEXT = 2

DOT_CALL_RE = re.compile(r"\b([A-Za-z_]\w*)\s*\.\s*([A-Za-z_]\w*)")
GLOBAL_CALL_RE = re.compile(r"(?<![\w.:])([A-Za-z_]\w*)\s*\(")
LUA_NON_CODE = re.compile(
    r"--\[(?P<comment>=*)\[.*?(?:\](?P=comment)\]|\Z)|--[^\n]*"
    r"|\[(?P<string>=*)\[.*?(?:\](?P=string)\]|\Z)"
    r"|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'", re.DOTALL)
COLON_CALL_RE = re.compile(r"\b[A-Za-z_]\w*:([A-Za-z_]\w*)")
# Bound inference to straight-line Lua. Crossing a branch, scope boundary or
# reassignment can change the object behind a perfectly ordinary local name.
LUA_BLOCK_START = re.compile(r"(?=\b(?:function|end|else|elseif|do|repeat|until)\b)")
METHOD_USE = re.compile(r"(?:(?<![\w.:])([A-Za-z_]\w*)\s*)?:\s*([A-Za-z_]\w*)\s*\(")
ASSIGNMENT = re.compile(r"(?<![\w.:])([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)\s*=(?!=)")
LOCAL_DECLARATION = re.compile(r"\blocal\s+(\w+(?:\s*,\s*\w+)*)[ \t]*(?:;|$)", re.MULTILINE)
CALL_RESULT = re.compile(r"([A-Za-z_]\w*)\s*([.:])\s*([A-Za-z_]\w*)\s*\([^()\n]*\)")
KNOWN_RESULTS = {
    "Effect.CreateEffect": "Effect", "Effect.GlobalEffect": "Effect",
    "Group.CreateGroup": "Group", "Group.FromCards": "Group",
    "Duel.GetMatchingGroup": "Group", "Duel.GetFieldGroup": "Group",
    "Duel.GetOperatedGroup": "Group", "Duel.GetDecktopGroup": "Group",
    "Duel.SelectMatchingCard": "Group", "Duel.GetFirstTarget": "Card",
    ":GetHandler": "Card", ":GetFirst": "Card", ":GetNext": "Card",
    ":GetOverlayGroup": "Group", ":GetMaterial": "Group", ":Filter": "Group",
}
SCRIPT_CONSTANT_RE = re.compile(r"\b[A-Z][A-Z0-9_]*_[A-Z0-9_]+\b")
SCRIPT_RE = re.compile(r"^c(\d+)\.lua$", re.IGNORECASE)

TYPE_LABELS = [
    (0x1, "Monster"),
    (0x2, "Spell"),
    (0x4, "Trap"),
    (0x10, "Normal"),
    (0x20, "Effect"),
    (0x40, "Fusion"),
    (0x80, "Ritual"),
    (0x100, "Trap Monster"),
    (0x200, "Spirit"),
    (0x400, "Union"),
    (0x800, "Gemini"),
    (0x1000, "Tuner"),
    (0x2000, "Synchro"),
    (0x4000, "Token"),
    (0x10000, "Quick-Play"),
    (0x20000, "Continuous"),
    (0x40000, "Equip"),
    (0x80000, "Field"),
    (0x100000, "Counter"),
    (0x200000, "Flip"),
    (0x400000, "Toon"),
    (0x800000, "Xyz"),
    (0x1000000, "Pendulum"),
    (0x2000000, "Special Summon"),
    (0x4000000, "Link"),
]
RUSH_TYPE_LABELS = TYPE_LABELS + [(0x8, "Legend"), (0x8000, "Maximum")]

# datas.category is the client/editor search mask, NOT Lua's CATEGORY_* mask.
# Keep aligned with DataEditorX cardinfo_english.txt's ##category section.
CATEGORY_LABELS = [
    (0x1, "S/T Destroy"),
    (0x2, "Destroy Monster"),
    (0x4, "Banish"),
    (0x8, "Graveyard"),
    (0x10, "Back to Hand"),
    (0x20, "Back to Deck"),
    (0x40, "Destroy Hand"),
    (0x80, "Destroy Deck"),
    (0x100, "Draw"),
    (0x200, "Search"),
    (0x400, "Recovery"),
    (0x800, "Position"),
    (0x1000, "Control"),
    (0x2000, "Change ATK/DEF"),
    (0x4000, "Piercing"),
    (0x8000, "Repeat Attack"),
    (0x10000, "Limit Attack"),
    (0x20000, "Direct Attack"),
    (0x40000, "Special Summon"),
    (0x80000, "Token"),
    (0x100000, "Type-Related"),
    (0x200000, "Property-Related"),
    (0x400000, "Damage LP"),
    (0x800000, "Recover LP"),
    (0x1000000, "Destroy"),
    (0x2000000, "Select"),
    (0x4000000, "Counter"),
    (0x8000000, "Gamble"),
    (0x10000000, "Fusion-Related"),
    (0x20000000, "Tuner-Related"),
    (0x40000000, "Xyz-Related"),
    (0x80000000, "Negate Effect"),
    (0x100000000, "Ritual-Related"),
    (0x200000000, "Pendulum-Related"),
    (0x400000000, "Link-Related"),
    (0x800000000, "Hand Trap"),
]


@dataclass(frozen=True)
class CardRecord:
    id: int
    name: str
    desc: str
    type: int
    atk: int
    defense: int
    level: int
    race: int
    attribute: int
    category: int


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def safe_filename(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name)


def clean_generated_dir(path: Path) -> None:
    if not path.resolve().is_relative_to(DOCS_DIR.resolve()):
        raise ValueError(f"Refusing to clean generated directory outside docs: {path}")
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def load_api_names(format: str = "standard") -> tuple[set[str], dict[str, list[str]]]:
    api_json = GENERATED_DIR / "api_functions.generated.json"
    if not api_json.exists():
        raise FileNotFoundError(
            f"Missing {api_json}. Run Tools/FunctionDocs/generate_function_docs.py first."
        )
    payload = json.loads(read_text(api_json))
    names = {entry["name"] for entry in payload["functions"]}
    if format == "rush":
        rush_payload = json.loads(read_text(GENERATED_DIR / "rush" / "api_functions.generated.json"))
        names.update(entry["name"] for entry in rush_payload["functions"])
    by_short: dict[str, list[str]] = {}
    for name in names:
        if "." not in name:
            continue
        namespace, short = name.rsplit(".", 1)
        if namespace in {"Card", "Effect", "Group"}:
            by_short.setdefault(short, []).append(name)
    return names, by_short


def load_cards(database: Path = CARDS_DB) -> dict[int, CardRecord]:
    if not database.exists():
        raise FileNotFoundError(f"Missing card database: {database}")
    # These are vendored, immutable snapshots. A read-only WAL-mode database
    # otherwise still creates -wal/-shm sidecars in a fresh checkout.
    con = sqlite3.connect(database.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        rows = con.execute(
            """
            select datas.id, texts.name, texts.desc, datas.type, datas.atk,
                   datas.def, datas.level, datas.race, datas.attribute, datas.category
            from datas
            join texts on texts.id = datas.id
            """
        ).fetchall()
    finally:
        con.close()
    return {
        int(row[0]): CardRecord(
            id=int(row[0]),
            name=row[1] or f"Card {row[0]}",
            desc=row[2] or "",
            type=int(row[3] or 0),
            atk=int(row[4] or 0),
            defense=int(row[5] or 0),
            level=int(row[6] or 0),
            race=int(row[7] or 0),
            attribute=int(row[8] or 0),
            category=int(row[9] or 0),
        )
        for row in rows
    }


def format_stat(value: int) -> str:
    if value == -2:
        return "?"
    if value < 0:
        return "-"
    return str(value)


def labels_from_mask(value: int, labels: list[tuple[int, str]]) -> list[str]:
    return [label for bit, label in labels if value & bit]


def category_labels_from_mask(value: int) -> list[str]:
    # Some legacy category values are stored as signed 32-bit integers.
    mask = value & 0xFFFFFFFF if value < 0 else value
    return labels_from_mask(mask, CATEGORY_LABELS)


def lua_code(script: str) -> str:
    """Keep line numbers for linked snippets while excluding literals and comments."""
    return LUA_NON_CODE.sub(lambda m: " " + "\n" * m.group().count("\n"), script)


def result_namespace(call: re.Match[str]) -> str | None:
    receiver, separator, method = call.groups()
    return KNOWN_RESULTS.get(f"{receiver}.{method}" if separator == "." else f":{method}")


def shared_method_lines(code: str, method_names: dict[str, list[str]]) -> dict[str, list[int]]:
    """Zero-based lines for confirmed references. Bare keys retain unresolved method searches."""
    shared = {short: names for short, names in method_names.items() if len(names) > 1}
    lines = {name: [] for names in shared.values() for name in names}
    if not any(short in code for short in shared):
        return lines
    breaks = [m.start() for m in re.finditer("\n", code)]
    for ref in DOT_CALL_RE.finditer(code):
        name = ".".join(ref.groups())
        if name in lines:
            lines[name].append(bisect_right(breaks, ref.start()))

    start = 0
    for block in LUA_BLOCK_START.split(code):
        offset = start
        start += len(block)
        if not any(short in block for short in shared):
            continue
        uses = list(METHOD_USE.finditer(block))
        if not any(m[2] in shared for m in uses):
            continue
        evidence: dict[str, set[str]] = defaultdict(set)
        for use in uses:
            names = method_names.get(use[2], [])
            if use[1] and len(names) == 1:
                evidence[use[1]].add(names[0].split(".")[0])
        initial = re.match(r"function\s+[\w.]+\.initial_effect\s*\(\s*([A-Za-z_]\w*)\s*\)", block)
        if initial:
            evidence[initial[1]].add("Card")
        # A local declaration or assignment invalidates evidence from an older
        # binding. Recognize a single assignment from a known API return only.
        assignments: dict[str, tuple[int, str | None]] = {}
        for assignment in ASSIGNMENT.finditer(block):
            variables = [v.strip() for v in assignment[1].split(",")]
            rhs = block[assignment.end():].split("\n", 1)[0].strip().rstrip(";")
            result = CALL_RESULT.fullmatch(rhs)
            for variable in variables:
                kind = result_namespace(result) if result and len(variables) == 1 and variable not in assignments else None
                assignments[variable] = (assignment.end(), kind)
        for declaration in LOCAL_DECLARATION.finditer(block):
            for variable in declaration[1].split(","):
                assignments[variable.strip()] = (declaration.end(), None)
        for use in uses:
            receiver, short = use.groups()
            if short not in shared:
                continue
            kind = None
            if receiver in assignments:
                position, kind = assignments[receiver]
                if use.start() < position:
                    kind = None
            elif receiver and len(evidence[receiver]) == 1:
                kind = next(iter(evidence[receiver]))
            elif not receiver:
                chain = re.search(CALL_RESULT.pattern + r"\s*$", block[:use.start()])
                if chain:
                    kind = result_namespace(chain)
            if kind is None and short == "GetType":
                flag = re.match(r"\s*\)\s*(?:&|==|~=)\s*(EFFECT_TYPE_|TYPE_)", block[use.end():])
                if flag:
                    kind = "Effect" if flag[1] == "EFFECT_TYPE_" else "Card"
            qualified = f"{kind}.{short}"
            key = qualified if qualified in shared[short] else short
            lines.setdefault(key, []).append(bisect_right(breaks, offset + use.start()))
    for hits in lines.values():
        hits.sort()
    return lines


def extract_api_calls(code: str, api_names: set[str], method_names: dict[str, list[str]],
                      shared_lines: dict[str, list[int]] | None = None) -> list[str]:
    calls: set[str] = set()
    for namespace, short in DOT_CALL_RE.findall(code):
        namespace = {"aux": "Auxiliary", "RD": "RushDuel"}.get(namespace, namespace)
        name = f"{namespace}.{short}"
        if name in api_names:
            calls.add(name)
    for short in COLON_CALL_RE.findall(code):
        names = method_names.get(short, [])
        if len(names) == 1:
            calls.add(names[0])
    if shared_lines is None:
        shared_lines = shared_method_lines(code, method_names)
    calls.update(name for name, hits in shared_lines.items() if hits and name in api_names)
    calls.update(name for name in GLOBAL_CALL_RE.findall(code) if name in api_names)
    return sorted(calls)


def extract_script_constants(code: str) -> list[str]:
    return sorted(set(SCRIPT_CONSTANT_RE.findall(lua_code(code))))


def split_api_name(name: str) -> tuple[str, str]:
    if "." in name:
        return name.rsplit(".", 1)
    return "Global", name


def api_link(name: str, rush_names: set[str] | None = None) -> str:
    namespace, short = split_api_name(name)
    prefix = "/rush" if namespace == "RushDuel" or (rush_names and name in rush_names) else ""
    return f"{prefix}/api/functions/{safe_filename(namespace)}/{safe_filename(short)}"


def example_link(item: dict[str, object]) -> str:
    folder = "rush-cards" if item["format"] == "rush" else "cards"
    return f"/examples/{folder}/{item['id']}"


def markdown_table_escape(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("[", "\\[")
        .replace("]", "\\]")
        .replace("|", "\\|")
        .replace("\n", " ")
    )


def code_block(text: str) -> str:
    return text.replace("```", "` ` `")


def github_script_url(script_path: str) -> str:
    return f"https://github.com/ElderLich/MDPro4_Sacred_Book/blob/main/{script_path}"


def call_patterns(name: str) -> list[re.Pattern[str]]:
    namespace, short = split_api_name(name)
    escaped_short = re.escape(short)
    escaped_name = re.escape(name)
    patterns: list[str] = []

    if namespace == "Auxiliary":
        patterns.extend([
            rf"\baux\s*\.\s*{escaped_short}\b",
            rf"\bAuxiliary\s*\.\s*{escaped_short}\b",
        ])
    elif namespace == "RushDuel":
        patterns.extend([
            rf"\bRD\s*\.\s*{escaped_short}\b",
            rf"\bRushDuel\s*\.\s*{escaped_short}\b",
        ])
    elif namespace in {"Card", "Effect", "Group"}:
        patterns.extend([
            rf":\s*{escaped_short}\b",
            rf"\b{re.escape(namespace)}\s*\.\s*{escaped_short}\b",
        ])
    elif namespace == "Global":
        patterns.append(rf"(?<![\w.:]){escaped_short}\s*\(")
    else:
        patterns.append(rf"\b{escaped_name}\b")

    return [re.compile(pattern) for pattern in patterns]


def extract_call_snippet(script: str, name: str, code: str | None = None,
                         shared_lines: dict[str, list[int]] | None = None) -> str:
    patterns = call_patterns(name)
    lines = script.splitlines()
    code = lua_code(script) if code is None else code
    if shared_lines is None and split_api_name(name)[0] in {"Card", "Effect", "Group"}:
        shared_lines = shared_method_lines(code, load_api_names()[1])
    if shared_lines is not None and name in shared_lines:
        indices = shared_lines[name]
    else:
        indices = (i for i, line in enumerate(code.splitlines()) if any(p.search(line) for p in patterns))
    for index in indices:
        start = max(0, index - USAGE_SNIPPET_CONTEXT)
        end = min(len(lines), index + USAGE_SNIPPET_CONTEXT + 1)
        snippet = "\n".join(lines[start:end]).strip("\n")
        if len(snippet) > 1800:
            snippet = snippet[:1800].rstrip() + "\n-- ..."
        return snippet
    return ""


def count_api_calls(script: str, name: str, shared_lines: dict[str, list[int]] | None = None) -> int:
    if shared_lines is None and split_api_name(name)[0] in {"Card", "Effect", "Group"}:
        shared_lines = shared_method_lines(script, load_api_names()[1])
    if shared_lines is not None and name in shared_lines:
        return len(shared_lines[name])
    return sum(len(pattern.findall(script)) for pattern in call_patterns(name))


def usage_by_function(examples: list[dict[str, object]]) -> dict[str, list[dict[str, object]]]:
    usage: dict[str, list[dict[str, object]]] = {}
    for item in examples:
        for name in item["api_calls"]:
            usage.setdefault(str(name), []).append(item)
    return usage


def sort_usage_items(
    items: list[dict[str, object]],
    featured_ids: set[int],
) -> list[dict[str, object]]:
    return sorted(
        items,
        key=lambda item: (
            int(item["id"]) not in featured_ids,
            -len(item["api_calls"]),
            -int(item["desc_length"]),
            str(item["name"]).casefold(),
            int(item["id"]),
        ),
    )


def api_page_path(name: str, format: str = "standard") -> Path:
    namespace, short = split_api_name(name)
    root = DOCS_DIR / "rush" if format == "rush" else DOCS_DIR
    return root / "api" / "functions" / safe_filename(namespace) / f"{safe_filename(short)}.md"


def rush_helper_callers(payload: dict) -> dict[str, dict[str, tuple[str, int, str]]]:
    """Find explicit helper references inside the active bootstrap definitions."""
    definitions = {}
    names = {doc["name"] for doc in payload["functions"]}
    for doc in payload["functions"]:
        src = doc["source_files"][0]
        definitions[src["path"], src["line"]] = doc["name"]
    callers: dict[str, dict[str, tuple[str, int, str]]] = {}
    tokens = re.compile(r"\b(?:function|if|do|repeat|end|until)\b|\b(?:RD|RushDuel)\s*\.\s*(\w+)")
    for path in payload["metadata"]["source_files"]:
        source = read_text(WORKSPACE / path)
        raw_lines = source.splitlines()
        caller = None
        depth = 0
        for line_num, line in enumerate(lua_code(source).splitlines(), 1):
            if not caller:
                caller = definitions.get((path, line_num))
                if not caller:
                    continue
            for token in tokens.finditer(line):
                if token[1]:
                    target = f"RushDuel.{token[1]}"
                    if target in names and target != caller:
                        callers.setdefault(target, {}).setdefault(caller, (path, line_num, raw_lines[line_num - 1].strip()))
                elif token[0] in {"end", "until"}:
                    depth -= 1
                    if depth == 0:
                        caller = None
                        break
                else:
                    depth += 1
    return callers


def tutorial_links_by_function(format: str = "standard") -> dict[str, list[tuple[str, str]]]:
    """Connect explicitly linked APIs back to their authored learning pages."""
    prefix = "/rush/api/functions/" if format == "rush" else "/api/functions/"
    pattern = re.compile(r"\]\(" + re.escape(prefix) + r"([^/\s]+)/([^/#?)\s]+)(?:#[^)\s]*)?\)")
    lessons: dict[str, list[tuple[str, str]]] = {}
    for page in sorted((DOCS_DIR / "learn").glob("*.md")):
        text = read_text(page)
        heading = re.search(r"^# (.+)$", text, re.MULTILINE)
        if not heading:
            continue
        # Examples can contain Markdown as data; only prose links are routes.
        prose = re.sub(r"^(```|~~~).*?^\1[^\n]*$", "", text, flags=re.MULTILINE | re.DOTALL)
        names = {f"{namespace}.{short.removesuffix('.md')}" for namespace, short in pattern.findall(prose)}
        for name in names:
            lessons.setdefault(name, []).append((heading.group(1).strip(), f"/learn/{page.stem}"))
    return lessons


def append_api_usage_sections(examples: list[dict[str, object]], featured_ids: set[int], format: str = "standard") -> None:
    generated = GENERATED_DIR / "rush" if format == "rush" else GENERATED_DIR
    api_payload = json.loads(read_text(generated / "api_functions.generated.json"))
    usage = usage_by_function(examples)
    tutorials = tutorial_links_by_function(format)
    callers = rush_helper_callers(api_payload) if format == "rush" else {}

    for doc in api_payload["functions"]:
        name = str(doc["name"])
        page = api_page_path(name, format)
        if not page.exists():
            continue

        items = sort_usage_items(usage.get(name, []), featured_ids)
        lines = [""]
        if name in tutorials:
            lines.extend(["## Guided Examples", "", "Learn how to use this function in context:", ""])
            lessons = tutorials[name]
            lines.extend(f"- [{title}]({url})" for title, url in lessons[:6])
            if len(lessons) > 6:
                lines.extend(["", f"::: details More guided lessons ({len(lessons) - 6})", ""])
                lines.extend(f"- [{title}]({url})" for title, url in lessons[6:])
                lines.extend(["", ":::"])
            lines.append("")
        lines.extend([
            "## Used By",
            "",
        ])
        short = doc["short_name"]
        if examples and name in examples[0]["_shared_lines"]:
            lines.extend([f"Shared method names are attributed using the namespace or evidence of the receiver's type "
                          f"in the Lua source. [Search all uses of `{short}`, including unresolved receivers]"
                          f"(/tools/script-explorer?format={format}&mode=code&q={short}).", ""])

        if not items:
            matching_callers = callers.get(name, {})
            if matching_callers:
                caller, (path, line, excerpt) = next(iter(matching_callers.items()))
                lines.extend([
                    f"The Rush library uses this helper inside [`{caller}`]({api_link(caller)}).",
                    "", "```lua", code_block(excerpt), "```", "",
                    f"[Read the call in {Path(path).name}]({github_script_url(path)}#L{line})",
                ])
                other_callers = list(matching_callers)[1:]
                if other_callers:
                    lines.extend(["", "Also used by " + ", ".join(
                        f"[`{other}`]({api_link(other)})" for other in other_callers) + "."])
            else:
                lines.append(f"The {format.title()} card-script index contains no direct reference to `{name}`.")
        else:
            count = len(items)
            noun = "script" if count == 1 else "scripts"
            lines.extend([f"[Explore {count:,} {format.title()} card {noun} referencing `{name}`]"
                          f"(/tools/script-explorer?format={format}&mode=code&q={name}).", ""])
            fold_table = count > 3
            if fold_table:
                lines.extend([f"::: details Browse {min(count, USAGE_TABLE_LIMIT)} matching cards", ""])
            lines.extend(["| Card | ID | Script | References |", "| --- | ---: | --- | ---: |"])
            for item in items[:USAGE_TABLE_LIMIT]:
                card_id = int(item["id"])
                card_name = markdown_table_escape(str(item["name"]))
                card_label = (
                    f"[{card_name}]({example_link(item)})"
                    if card_id in featured_ids
                    else card_name
                )
                script_path = str(item["script"])
                detected_calls = count_api_calls(str(item["_script_code"]), name, item["_shared_lines"])
                lines.append(
                    f"| {card_label} | `{card_id}` | [{markdown_table_escape(script_path)}]({github_script_url(script_path)}) | {detected_calls} |"
                )
            if fold_table:
                lines.extend(["", ":::"])

            snippet_entries: list[tuple[dict[str, object], str]] = []
            for item in items:
                snippet = extract_call_snippet(str(item["_script_text"]), name, str(item["_script_code"]), item["_shared_lines"])
                if snippet:
                    snippet_entries.append((item, snippet))
                if len(snippet_entries) >= USAGE_SNIPPET_LIMIT:
                    break

            lines.extend(["", "## Script Examples", ""])
            if not snippet_entries:
                lines.append("No direct snippet was generated for this function call pattern yet.")
            else:
                for item, snippet in snippet_entries:
                    card_id = int(item["id"])
                    script_path = str(item["script"])
                    lines.extend(
                        [
                            f"### {item['name']} (`{card_id}`)",
                            "",
                            f"Source: [{script_path}]({github_script_url(script_path)})",
                            "",
                            "```lua",
                            code_block(snippet),
                            "```",
                            "",
                        ]
                    )

        page_text = read_text(page).rstrip()
        for marker in ("\n## Guided Examples\n", "\n## Used By\n"):
            if marker in page_text:
                page_text = page_text.split(marker, 1)[0].rstrip()
        write_text(page, page_text + "\n" + "\n".join(lines).rstrip())


def write_api_overview() -> None:
    # Cross-reference the site routes here; the standalone generated wiki
    # contains only the standard reference and has no Rush or learning pages.
    write_text(DOCS_DIR / "api" / "index.md", """# API

Choose the reference for the scripting layer you need. These pages follow this project's MDPro4/YGOPro core and helper sources; available functions can differ between simulators.

## Choose a Reference

| Reference | What you will find |
| --- | --- |
| [Core and standard helper functions](functions/) | `Card`, `Effect`, `Group`, `Duel`, and standard Lua helpers. |
| [Standard constants](constants) | Locations, events, effect codes, and standard-format flags. |
| [Rush Duel helpers](/rush/api/functions/) | The `RushDuel` namespace and its `RD` alias. |
| [Rush Duel constants](/rush/api/constants) | Constants defined by the Rush rules and helper library. |

## Using the Rush API

Rush scripts use `Card`, `Effect`, `Group`, and `Duel` alongside the Rush helpers, so you will use both references. The matching Rush bootstrap must load the helper library and rules before your card script runs; the database's Rush label alone does not enable them.

Start with the [Rush API overview](/rush/api/), or follow the [Rush Duel learning path](/learn/rush-duel) for complete examples. Keep Rush-specific constants separate from the standard definitions.

## Sources

- `ygopro-core/lib*.cpp`
- `Define/def.lua`
- `Utilities/utility.lua`
- `Utilities/procedure.lua`
- `Rush/Utilities/RD*.lua` and `Rush/Utilities/special.lua`
""")


def sync_api_reference(format: str = "standard") -> None:
    generated = GENERATED_DIR / "rush" if format == "rush" else GENERATED_DIR
    source = generated / "wiki" / "api"
    if not source.exists():
        raise FileNotFoundError(
            f"Missing {source}. Run Tools/FunctionDocs/generate_function_docs.py first."
        )
    target = DOCS_DIR / "rush" / "api" if format == "rush" else DOCS_DIR / "api"
    clean_generated_dir(target)
    shutil.copytree(source, target, dirs_exist_ok=True)
    if format == "standard":
        write_api_overview()


def linked_example_ids(format: str = "standard") -> set[int]:
    folder = "rush-cards" if format == "rush" else "cards"
    pattern = re.compile(r"/examples/" + folder + r"/(\d+)")
    ids = {int(card_id)
           for section in (DOCS_DIR / "learn", DOCS_DIR / "guides")
           for page in section.glob("*.md")
           for card_id in pattern.findall(read_text(page))}
    data = DOCS_DIR / "public" / "data"
    published = (data / "rush" if format == "rush" else data) / "featured-card-ids.json"
    if published.is_file():
        ids.update(json.loads(read_text(published)))
    return ids


def scan_examples(format: str = "standard") -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    api_names, method_names = load_api_names(format)
    scripts_dir = RUSH_SCRIPTS_DIR if format == "rush" else SCRIPTS_DIR
    cards = load_cards(RUSH_CARDS_DB if format == "rush" else CARDS_DB)
    rush_names = set()
    if format == "rush":
        rush_payload = json.loads(read_text(GENERATED_DIR / "rush" / "api_functions.generated.json"))
        rush_names = {entry["name"] for entry in rush_payload["functions"]}
    examples: list[dict[str, object]] = []

    for script_path in sorted(scripts_dir.glob("c*.lua")):
        match = SCRIPT_RE.match(script_path.name)
        if not match:
            continue
        card_id = int(match.group(1))
        script = read_text(script_path)
        card = cards.get(
            card_id,
            CardRecord(card_id, f"Card {card_id}", "", 0, 0, 0, 0, 0, 0, 0),
        )
        code = lua_code(script)
        shared_lines = shared_method_lines(code, method_names)
        unresolved = sorted(name for name, hits in shared_lines.items() if hits and "." not in name)
        calls = extract_api_calls(code, api_names, method_names, shared_lines)
        constants = extract_script_constants(code)
        examples.append(
            {
                "id": card.id,
                "format": format,
                "name": card.name,
                "script": script_path.relative_to(WORKSPACE).as_posix(),
                **({"missing_card_data": True} if card_id not in cards else {}),
                "type": card.type,
                "atk": card.atk,
                "def": card.defense,
                "level": card.level,
                "race": card.race,
                "attribute": card.attribute,
                "category": card.category,
                "desc": card.desc,
                "card_type_labels": labels_from_mask(card.type, RUSH_TYPE_LABELS if format == "rush" else TYPE_LABELS),
                "category_labels": category_labels_from_mask(card.category),
                "api_calls": calls,
                **({"unresolved_methods": unresolved} if unresolved else {}),
                "api_links": {name: api_link(name, rush_names) for name in calls} if format == "rush" else {},
                "script_constants": constants,
                "script_length": len(script),
                "desc_length": len(card.desc),
                "_desc": card.desc,
                "_script_text": script,
                "_script_code": code,
                "_shared_lines": shared_lines,
            }
        )

    featured = sorted(
        examples,
        key=lambda item: (
            format == "rush" and int(item["id"]) not in RUSH_TUTORIAL_IDS,
            -len(item["api_calls"]),
            -int(item["desc_length"]),
            str(item["name"]).casefold(),
            int(item["id"]),
        ),
    )[:EXAMPLE_LIMIT]
    # Keep lesson links and previously published URLs when the ranking changes.
    featured_ids = {int(item["id"]) for item in featured}
    required_ids = linked_example_ids(format) - featured_ids
    featured.extend(item for item in examples if int(item["id"]) in required_ids)
    return examples, featured


def write_id_usage_index(path: Path, usage: dict[str, list[int]]) -> None:
    for card_ids in usage.values():
        card_ids.sort()
    usage = dict(sorted(usage.items(), key=lambda pair: pair[0].casefold()))
    lines = ["{"]
    for index, (name, card_ids) in enumerate(usage.items()):
        comma = "," if index + 1 < len(usage) else ""
        encoded_name = json.dumps(name, ensure_ascii=False)
        encoded_ids = json.dumps(card_ids, ensure_ascii=False, separators=(",", ":"))
        lines.append(f"  {encoded_name}: {encoded_ids}{comma}")
    lines.append("}")
    write_text(path, "\n".join(lines))


def write_examples(format: str = "standard") -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    examples, featured = scan_examples(format)
    examples_dir = DOCS_DIR / "examples"
    cards_dir = examples_dir / ("rush-cards" if format == "rush" else "cards")
    clean_generated_dir(cards_dir)

    public_dir = DOCS_DIR / "public" / "data"
    if format == "rush":
        public_dir /= "rush"
    public_dir.mkdir(parents=True, exist_ok=True)
    featured_ids = {int(item["id"]) for item in featured}
    public_examples = [
        {
            key: value
            for key, value in item.items()
            if not key.startswith("_") and key != "script_constants"
        }
        for item in examples
    ]
    write_text(public_dir / "card-examples.json", json.dumps(public_examples, ensure_ascii=False, indent=2))
    write_text(public_dir / "featured-card-ids.json", json.dumps(sorted(featured_ids), ensure_ascii=False, indent=2))

    function_usage: dict[str, list[int]] = {}
    for item in public_examples:
        for name in item["api_calls"]:
            function_usage.setdefault(str(name), []).append(int(item["id"]))
    write_id_usage_index(public_dir / "function-usage.json", function_usage)

    constant_usage: dict[str, list[int]] = {}
    for item in examples:
        for name in item["script_constants"]:
            constant_usage.setdefault(str(name), []).append(int(item["id"]))
    write_id_usage_index(public_dir / "constant-usage.json", constant_usage)

    for item in featured:
        card_id = int(item["id"])
        page = cards_dir / f"{card_id}.md"
        calls = list(item["api_calls"])
        api_lines = [f"- [`{name}`]({item['api_links'].get(name, api_link(name))})" for name in calls[:40]]
        if len(calls) > 40:
            api_lines.append(f"- ...and {len(calls) - 40} more")
        if not api_lines:
            api_lines = ["- No generated API calls detected."]

        lines = [
            f"# {item['name']}",
            "",
            f"- **Card ID:** `{card_id}`",
            f"- **Format:** {'Rush Duel' if format == 'rush' else 'Standard'}",
            f"- **Script:** `{item['script']}`",
            "",
            "## Stats",
            "",
            "| Field | Value |",
            "| --- | --- |",
            f"| Type | `0x{int(item['type']):x}` |",
            f"| ATK | {format_stat(int(item['atk']))} |",
            f"| DEF | {format_stat(int(item['def']))} |",
            f"| Level/Rank/Link | `0x{int(item['level']):x}` |",
            f"| Race | `0x{int(item['race']):x}` |",
            f"| Attribute | `0x{int(item['attribute']):x}` |",
            f"| Category | `0x{int(item['category']):x}` |",
            "",
            "## Card Text",
            "",
            "```text",
            code_block(str(item["_desc"]).strip() or "(no text in this format's database)"),
            "```",
            "",
            "## Detected API Calls",
            "",
            *api_lines,
            "",
            "## Script",
            "",
            "```lua",
            code_block(str(item["_script_text"]).rstrip()),
            "```",
            "",
        ]
        write_text(page, "\n".join(lines))

    index_lines = [
        "# Card Script Examples",
        "",
        "Generated from `rush_cards.cdb` and `Rush/Scripts/`." if format == "rush" else "Generated from `cards.cdb` and `Scripts/`.",
        "",
        f"- Script files scanned: **{len(examples)}**",
        f"- Featured pages generated: **{len(featured)}**",
        "- Full machine-readable index: `/data/card-examples.json`",
        "- Featured card IDs: `/data/featured-card-ids.json`",
        "- Function usage index: `/data/function-usage.json`",
        "- Constant usage index: `/data/constant-usage.json`",
        f"- Interactive search: [Script Explorer](/tools/script-explorer?format={format})",
        "",
        "Browse scripts with many detected API calls, examples used in lessons, and previously featured cards. Search the full collection in Script Explorer by card ID, name, script path, Lua function, or constant.",
        "",
        "## Case Studies",
        "",
        "| Card | ID | Focus | Script |",
        "| --- | ---: | --- | --- |",
        "| [Mind Scan](mind-scan) | `34298391` | Continuous Trap information effects, `EFFECT_REVEAL_ONFIELD`, and declared-name negation | `Scripts/c34298391.lua` |",
        "",
        "## Featured Examples",
        "",
        "| Card | ID | API Calls | Script |",
        "| --- | ---: | ---: | --- |",
    ]
    for item in featured:
        card_id = int(item["id"])
        index_lines.append(
            "| "
            f"[{markdown_table_escape(str(item['name']))}]({example_link(item)})"
            f" | `{card_id}` | {len(item['api_calls'])} | `{item['script']}` |"
        )
    if format == "rush":
        index_lines[0] = "# Rush Duel Script Examples"
        start = index_lines.index("## Case Studies")
        end = index_lines.index("## Featured Examples")
        index_lines[start:end] = ["Study the [Rush Duel learning track](/learn/rush-duel) before adapting these scripts.", ""]
        index_lines = [line.replace("`/data/", "`/data/rush/") for line in index_lines]
    else:
        index_lines[4:4] = ["See also [Rush Duel examples](/examples/rush) and the [Rush Duel learning track](/learn/rush-duel).", ""]
    write_text(examples_dir / ("rush.md" if format == "rush" else "index.md"), "\n".join(index_lines))
    return examples, featured


def write_navigation(featured: list[dict[str, object]]) -> None:
    """Only generated navigation belongs here; keep authored site config intact."""
    namespaces = sorted((DOCS_DIR / "api" / "functions").glob("*"))
    payload = {
        "namespaces": [
            {"text": path.name, "link": f"/api/functions/{path.name}/"}
            for path in namespaces if path.is_dir()
        ],
        "examples": [
            {"text": str(item["name"])[:42], "link": example_link(item)}
            for item in featured if item["format"] == "standard"
        ][:24],
    }
    write_text(DOCS_DIR / ".vitepress" / "navigation.generated.json", json.dumps(payload, ensure_ascii=False, indent=2))


def main() -> int:
    write_card_catalogs()
    sync_api_reference()
    examples, featured = write_examples()
    featured_ids = {int(item["id"]) for item in featured}
    append_api_usage_sections(examples, featured_ids)
    sync_api_reference("rush")
    rush_examples, rush_featured = write_examples("rush")
    append_api_usage_sections(rush_examples, {int(item["id"]) for item in rush_featured}, "rush")
    write_navigation(featured)
    print(f"Synced API reference into {DOCS_DIR / 'api'}")
    print(f"Generated {len(featured)} featured card example pages")
    print(f"Indexed {len(rush_examples)} Rush scripts with {len(rush_featured)} featured pages")
    print("Added API usage sections")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
