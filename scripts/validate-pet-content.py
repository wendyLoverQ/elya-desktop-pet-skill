"""Validate a rich CCV3 card, a complete memory pack and its source evidence."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import unicodedata


def require(condition, message):
    if not condition:
        raise ValueError(message)


def normalized(value):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", value)).casefold()


def text(value):
    return isinstance(value, str) and bool(value.strip())


def validate(card, pack, provenance):
    require(card.get("spec") == "chara_card_v3" and card.get("spec_version") == "3.0", "Card must be CCV3 3.0")
    data = card.get("data")
    require(isinstance(data, dict), "Card data must be an object")
    for name in ("name", "description", "personality", "scenario", "first_mes", "mes_example"):
        require(text(data.get(name)), f"Card {name} must contain actual content")
    for name in ("creator_notes", "system_prompt", "post_history_instructions", "creator", "character_version"):
        require(isinstance(data.get(name), str), f"Card {name} must be a string")
    require(isinstance(data.get("extensions"), dict), "Card extensions must be an object")
    for name in ("alternate_greetings", "group_only_greetings", "tags"):
        require(isinstance(data.get(name), list) and all(isinstance(v, str) for v in data[name]), f"Card {name} must be a string array")
    greetings = data["alternate_greetings"]
    require(len(greetings) >= 6 and all(text(v) for v in greetings), "At least 6 actual alternate greetings are required")
    require(len({normalized(v) for v in greetings}) == len(greetings), "Alternate greetings repeat")
    dialogues = [value.strip() for value in data["mes_example"].split("<START>") if value.strip()]
    require(len(dialogues) >= 20, "At least 20 dialogue scenarios are required")
    require(all("{{user}}" in v and "{{char}}" in v for v in dialogues), "Each dialogue needs both user and character lines")
    require(len({normalized(v) for v in dialogues}) == len(dialogues), "Dialogue scenarios repeat")
    assets = data.get("assets")
    require(isinstance(assets, list) and any(
        isinstance(a, dict) and a.get("type") == "icon" and a.get("name") == "main" and
        text(a.get("uri")) and text(a.get("ext")) for a in assets
    ), "Card requires its real main icon asset")
    book = data.get("character_book")
    require(isinstance(book, dict), "Card needs a world book")
    entries = book.get("entries")
    require(isinstance(entries, list) and len(entries) >= 40, "At least 40 world book entries are required")
    world_contents = set()
    for entry in entries:
        require(isinstance(entry, dict), "World book entries must be objects")
        require(isinstance(entry.get("keys"), list) and entry["keys"] and all(text(k) for k in entry["keys"]), "World book keys are missing")
        require(text(entry.get("content")), "World book content is missing")
        require(isinstance(entry.get("extensions"), dict), "World book extensions are missing")
        require(entry.get("enabled") is True and isinstance(entry.get("use_regex"), bool), "World book entry must be enabled and specify use_regex")
        require(isinstance(entry.get("insertion_order"), int) and not isinstance(entry["insertion_order"], bool), "World book insertion_order must be an integer")
        content = normalized(entry["content"])
        require(content not in world_contents, "World book content repeats")
        world_contents.add(content)
    envelope = pack.get("envelope")
    require(isinstance(envelope, dict) and envelope.get("format") == "elya-memory" and envelope.get("version") == 2, "Memory pack must use elya-memory version 2")
    memories = envelope.get("items")
    require(isinstance(memories, list) and len(memories) >= 200, "At least 200 distinct memories are required")
    evidence_items = provenance.get("items")
    require(isinstance(evidence_items, list), "Provenance items must be an array")
    evidence = {}
    for item in evidence_items:
        require(isinstance(item, dict) and text(item.get("normalizedKey")), "Provenance key is missing")
        require(item["normalizedKey"] not in evidence, "Provenance keys repeat")
        require(text(item.get("source")) and text(item.get("evidence")), "Every provenance record needs source and evidence")
        evidence[item["normalizedKey"]] = item
    keys, contents = set(), set()
    for memory in memories:
        require(isinstance(memory, dict) and text(memory.get("normalizedKey")) and text(memory.get("content")), "Memory content or key is missing")
        key, content = memory["normalizedKey"], normalized(memory["content"])
        require(key not in keys and content not in contents, "Memory key or normalized content repeats")
        require(isinstance(memory.get("importance"), int) and not isinstance(memory["importance"], bool) and 0 <= memory["importance"] <= 100, "Memory importance must be an integer in [0, 100]")
        require(key in evidence, f"Memory has no evidence: {key}")
        keys.add(key)
        contents.add(content)
    targets = pack.get("targets")
    require(isinstance(targets, list) and len(targets) == len(memories), "Every memory must map to a role")
    indices = []
    roles = set()
    for target in targets:
        require(isinstance(target, dict) and isinstance(target.get("index"), int) and not isinstance(target["index"], bool) and text(target.get("roleId")), "Invalid memory target")
        indices.append(target["index"])
        roles.add(target["roleId"])
    require(sorted(indices) == list(range(len(memories))) and len(roles) == 1, "Memories must map exactly once to the same role")
    require(text(pack.get("importBatch")), "Memory import batch is missing")
    return {
        "status": "structure_valid",
        "cardFormat": "ccv3",
        "dialogueScenarios": len(dialogues),
        "alternateGreetings": len(greetings),
        "worldBookEntries": len(entries),
        "distinctMemories": len(keys),
        "evidenceCoverage": len(keys),
        "memoryRoles": sorted(roles),
        "provenanceCategories": dict(Counter(evidence[k].get("category", "unspecified") for k in keys)),
        "factualAndSemanticReviewRequired": True,
        "runtimeBindingAndPlaybackValidationRequired": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("card", type=Path)
    parser.add_argument("memories", type=Path)
    parser.add_argument("provenance", type=Path)
    args = parser.parse_args()
    documents = [json.loads(path.read_text(encoding="utf-8")) for path in (args.card, args.memories, args.provenance)]
    require(all(isinstance(value, dict) for value in documents), "Inputs must be JSON objects")
    print(json.dumps(validate(*documents), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
