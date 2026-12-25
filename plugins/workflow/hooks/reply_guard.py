"""reply_guard.py: Claude Code Stop hook. Stdlib only, zero model tokens unless it fires.

The wording rules the owner had to repeat most, checked by code: when a reply meant for a person holds an em or en dash
or one of the banned phrases ("you're right", "good catch", "sorry" ...), Claude is sent back ONCE to rewrite it. The
second try always passes, so a reply can never loop or get lost. Code, quoted text and block quotes are not checked, so
quoting someone is fine.

Silent for scripted runs (`claude -p`, the SDKs) and for replies that are pure JSON: other programs read those.
A crash is swallowed: a broken guard must never hold a reply back.

Config (optional), key "reply_guard" in ~/.claude/workflow.json or <project>/.claude/workflow.json:
  {"banned": ["regex", ...], "dashes": false, "off": true}
"banned" adds to the built-in list; "dashes" and "off" count only in the user's own file.
Test: hooks/test_hooks.py.
"""
import json, os, re, sys

BANNED = [r"you(?:'re| are) (?:absolutely |totally |completely )?right\b", r"good catch", r"fair (?:hit|point|enough)",
          r"(?:that's|that is) on me", r"(?:it's |that's )?your call\b", r"\bsorry\b", r"\bapolog(?:y|ies|i[sz]e)\b"]
NOT_PROSE = [r"```.*?(?:```|\Z)", r"`[^`\n]*`", r"(?m)^\s*>.*$", r"https?://\S+",
             r"\"[^\"\n]*\"", r"\u201c[^\u201d\n]*\u201d"]


def config():
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    home = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    cfg = {"banned": []}
    for folder in (os.path.join(root, ".claude"), home):
        try:
            with open(os.path.join(folder, "workflow.json"), encoding="utf-8") as f:
                part = json.load(f).get("reply_guard") or {}
            cfg["banned"] += list(part.get("banned") or [])
            if folder == home:                      # only the user's own file can loosen the check
                cfg.update({k: v for k, v in part.items() if k != "banned"})
        except (OSError, ValueError, AttributeError, TypeError):
            pass
    return cfg


def problems(text, cfg):
    text = text.replace("\u2019", "'")
    for pat in NOT_PROSE:
        text = re.sub(pat, " ", text, flags=re.S)
    found = []
    if cfg.get("dashes", True) and re.search("[\u2013\u2014]", text):
        found.append("an em or en dash")
    for pat in BANNED + cfg["banned"]:
        try:
            if m := re.search(pat, text, re.I):
                found.append(f"'{m.group(0)}'")
        except (re.error, TypeError):               # one bad pattern in a config must not switch the rest off
            continue
    return found


def main():
    d = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    if d.get("stop_hook_active") or (os.environ.get("CLAUDE_CODE_ENTRYPOINT") or "").startswith("sdk"):
        return
    text = (d.get("last_assistant_message") or "").strip()
    cfg = config()
    if not text or cfg.get("off"):
        return
    try:
        json.loads(text)
        return                                      # a program reads this one
    except ValueError:
        pass
    if found := problems(text, cfg):
        print(json.dumps({"decision": "block", "reason":
            "reply_guard: your last reply contains " + ", ".join(found) + ". The user does not want that wording. Send the "
            "whole reply again with the same facts, reworded, and do not mention this check."}))


if __name__ == "__main__":
    if sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit(0)
    try:
        main()
    except Exception:
        pass        # a broken guard must never hold a reply back
