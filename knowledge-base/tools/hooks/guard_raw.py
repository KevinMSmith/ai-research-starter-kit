"""Guard hook: refuse any tool call by the agent that would change raw/.

Claude Code runs this script before every file edit and every shell command (the setting is in .claude/settings.json).
It receives the planned tool call as JSON on its input. Exit code 2, with a reason, refuses the call and shows the
reason to the agent; exit code 0 lets the call through. raw/ holds the originals and is never changed (AGENTS.md): a
deposit goes through tools/deposit.py, which writes from Python and is not a tool call this hook sees.

A rule written in AGENTS.md is read by the agent and can be forgotten in a long session; this hook cannot be.

What it cannot see: a program that changes raw/ by itself, for example a Python script that opens a file there for
writing. `python tools/deposit.py verify` finds such a change afterwards, and Git restores a file that was committed.

Test by hand (it should print the refusal and exit with 2):
    echo {"tool_name":"Write","tool_input":{"file_path":"raw/x.md"}} | python tools/hooks/guard_raw.py
Standard library only.
"""
import fnmatch
import json
import os
import re
import sys

GUARDED = ("raw",)
RULE = ("{g}/ holds the originals and is never edited, renamed, overwritten or deleted (AGENTS.md). "
        "A deposit goes through `python tools/deposit.py add`; a correction is made downstream, in sources/ or kb/.")

# A blocked word counts only as the command word of a command, so `grep -i "move" raw/MANIFEST.md`, which only
# reads, is not refused.
VERBS = {"rm", "rmdir", "del", "erase", "remove-item", "ri", "mv", "move", "move-item", "mi", "ren", "rename",
         "rename-item", "rni", "clear-content", "clc", "set-content", "sc", "add-content", "ac", "out-file",
         "tee-object", "tee", "truncate", "touch", "new-item", "shred", "unlink"}
COPIES = {"cp", "copy", "copy-item", "cpi", "xcopy", "robocopy", "rsync", "install"}
CHANGE_DIR = {"cd", "pushd", "chdir", "set-location", "sl"}
QUOTED = r'"(?:\\.|[^"\\])*"|\'[^\']*\''
HEREDOC = r'<<-?\s*(["\']?)(\w+)\1([^\n]*)\n.*?\n\s*\2(?=\n|$)'
SPLIT = r'\|\||&&|[;\n|]|(?<![<>&])&(?![>&])'              # ; && || | & and new lines end a command
STARTS = r'\$\(|[`(){}]|\s-(?:exec|execdir|ok|okdir)(?=\s)'  # a command also starts after $( ` ( { and find -exec
WRAPPERS = {"sudo", "env", "xargs", "time", "nohup", "nice", "exec", "command", "builtin", "stdbuf", "timeout",
            "ionice", "then", "do", "else", "elif", "if", "while", "until", "!"}
WRAPPER_ARG = {"sudo": {"-u", "-g", "-C", "-D", "-h", "-p", "-r", "-t", "-U", "-T"},  # options that take a value
               "xargs": {"-I", "-n", "-P", "-L", "-s", "-d", "-E", "-a"}, "env": {"-u", "-C", "-S"},
               "nice": {"-n"}, "timeout": {"-s", "-k"}, "time": {"-f", "-o"}, "ionice": {"-c", "-n", "-p"}}
SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "eval", "cmd", "pwsh", "powershell"}


def command_words(text, depth=0):
    """(command word, the words after it) for each command in a shell line, quotes removed.

    The command word is the first word after VAR=value assignments and wrappers such as sudo, env, xargs, time
    and nohup. Commands inside $( ), backquotes, ( ), { }, find -exec and bash -c "..." count as well.
    """
    found = []
    for stmt in re.split(SPLIT, text):
        for piece in re.split(STARTS, stmt):
            words = [re.sub(r'["\']', '', w) for w in re.findall(r'(?:[^\s"\']+|"[^"]*"|\'[^\']*\')+', piece)]
            i = 0
            while i < len(words):
                if re.match(r'[A-Za-z_]\w*=', words[i]):
                    i += 1
                elif words[i].lower() in WRAPPERS:
                    takes = WRAPPER_ARG.get(words[i].lower(), ())
                    i += 1
                    while i < len(words) and (words[i].startswith("-") or re.match(r'[\d.]+[smhd]?$', words[i])):
                        i += 2 if words[i] in takes else 1
                else:
                    break
            if i >= len(words):
                continue
            name = re.sub(r'\.exe$', '', re.split(r'[\\/]', words[i].lstrip("\\"))[-1].lower())
            args = words[i + 1:]
            found.append((name, args))
            if name in SHELLS and depth < 20:
                inner = " ".join(a for a in args if not re.match(r'-|/[ck]$', a, re.I))
                found.extend(command_words(inner, depth + 1))
    return found


def changes_files(name, args):
    """True when this command word changes or removes files (the copy commands are judged by their target)."""
    if name in VERBS:
        return True
    if name == "sed":
        return any(a == "--in-place" or a.startswith("--in-place=") or re.match(r'-[^-]*i', a) for a in args)
    if name == "git":
        i = 0
        while i < len(args) and args[i].startswith("-"):
            i += 2 if args[i] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else 1
        return i < len(args) and args[i].lower() in ("rm", "mv")
    return False


def split_statements(text):
    """The commands of a shell line, one by one; a separator inside quotation marks does not end a command."""
    text = re.sub(HEREDOC, r'\3', text, flags=re.S)          # the text of a here-document is data, not a command
    kept = []

    def keep(match):
        kept.append(match.group(0))
        return "\0%d\0" % (len(kept) - 1)

    masked = re.sub(QUOTED, keep, text)
    return [re.sub(r'\0(\d+)\0', lambda m: kept[int(m.group(1))], part) for part in re.split(SPLIT, masked)]


def reaches_originals(text, root, depth=0):
    """The guarded folder that a shell line would change or delete, following `cd`, or None.

    This looks at the paths that a command names, resolved from the folder the command runs in. It therefore also
    sees the folder itself (`rm -rf raw`), a pattern that covers it (`rm -rf *`) and a folder that contains it.
    """
    here = root
    values = dict(re.findall(r'(?:^|[\s;&|(])([A-Za-z_]\w*)=["\']?([^\s"\';&|)]+)',
                             re.sub(HEREDOC, r'\3', text, flags=re.S)))

    def resolve(path):
        """The full path; a variable set in the same line is filled in. An unknown variable gives an empty text."""
        for _ in range(3):
            path = re.sub(r'\$\{?([A-Za-z_]\w*)\}?', lambda m: values.get(m.group(1), m.group(0)), path)
        path = os.path.expanduser(path)
        if path.startswith("$"):
            return ""
        return os.path.normcase(os.path.abspath(os.path.join(here, path.replace("\\", "/"))))

    def inside(path):
        p = resolve(path)
        for g in GUARDED:
            gdir = os.path.join(root, g)
            if p == gdir or p.startswith(gdir + os.sep):
                return g
        return None

    def covers(path):
        p = resolve(path)
        for g in GUARDED if p else ():
            gdir = os.path.join(root, g)
            if gdir.startswith(p.rstrip(os.sep) + os.sep) or (re.search(r'[*?\[]', path) and fnmatch.fnmatch(gdir, p)
                                                              and p.count(os.sep) == gdir.count(os.sep)):
                return g
        return None

    for part in split_statements(text):
        for target in re.findall(r'(?<![<>&\d])\d?>>?\s*("[^"]+"|\'[^\']+\'|[^\s"\'&|;<>()]+)', re.sub(
                r'(?<!>)\s(' + QUOTED + r')', " Q", part)):
            if inside(target.strip("\"'")):
                return inside(target.strip("\"'"))
        for piece in re.split(STARTS, re.sub(QUOTED, lambda m: re.sub(r'[`(){}]', "", m.group(0)), part)):
            for name, args in command_words(piece)[:1]:
                paths = [a for a in args if a and not re.match(r'-\w|--', a)]
                if name in CHANGE_DIR and paths:
                    here = resolve(paths[0]) or here
                elif name in SHELLS and depth < 5:
                    quoted = re.search(QUOTED, piece)       # bash -c "cd raw && rm x"
                    inner = quoted.group(0)[1:-1] if quoted else " ".join(
                        a for a in args if not re.match(r'-|/[ck]$', a, re.I))
                    g = reaches_originals(inner, root, depth + 1)
                    if g:
                        return g
                elif name == "find" and ("-delete" in args or re.search(r'-exec(?:dir)?\s+(?:rm|mv|shred|unlink|sed)\b',
                                                                        part)):
                    for a in paths[:1]:
                        if inside(a):
                            return inside(a)
                elif changes_files(name, args):
                    for a in paths:
                        g = inside(a) or (covers(a) if name in ("rm", "mv", "move", "remove-item", "ri", "del", "rmdir",
                                                                "move-item", "mi", "shred") else None)
                        if g:
                            return g
                elif name in COPIES and paths and inside(paths[-1]):
                    return inside(paths[-1])
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    tool = data.get("tool_name", "") or ""
    ti = data.get("tool_input", {}) or {}
    root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
    root = os.path.normcase(os.path.abspath(root))

    def guarded(path):
        if not path:
            return None
        p = os.path.normcase(os.path.abspath(os.path.join(root, path)))
        for g in GUARDED:
            gdir = os.path.join(root, g)
            if p == gdir or p.startswith(gdir + os.sep):
                return g
        return None

    def refuse(g):
        sys.stderr.write(RULE.format(g=g))
        return 2

    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        g = guarded(ti.get("file_path") or ti.get("notebook_path") or "")
        return refuse(g) if g else 0

    if tool == "apply_patch" or "*** Begin Patch" in str(ti.get("command", "")):
        # OpenAI's Codex describes a file change as a patch, with the paths inside the text
        for path in re.findall(r'^\*\*\* (?:Add File|Update File|Delete File|Move to): (.+?)\s*$', str(ti), re.M) or \
                re.findall(r'\*\*\* (?:Add File|Update File|Delete File|Move to): (.+?)\\n', str(ti)):
            g = guarded(path.strip())
            if g:
                return refuse(g)
        if tool == "apply_patch":
            return 0

    if tool in ("Bash", "PowerShell", "shell", "exec_command"):
        cmd = ti.get("command", "") or ti.get("cmd", "") or ""
        cmd = " ".join(cmd) if isinstance(cmd, list) else cmd
        g = reaches_originals(cmd, root)
        if g:
            return refuse(g)
        names = "|".join(GUARDED)
        token = r'(?:(?<=\s)|(?<=["\'(>])|^)(?:\.[\\/])?(' + names + r')[\\/]'
        root_pat = r'[\\/]'.join(re.escape(part) for part in re.split(r'[\\/]', root) if part)
        absolute = root_pat + r'[\\/](' + names + r')(?:[\\/]|\b)'
        # each statement is judged on its own: the verb and the guarded path must sit in the same segment
        for seg in re.split(SPLIT, cmd):
            hit = re.search(token, seg, re.I) or re.search(absolute, seg, re.I)
            if not hit:
                continue
            g = hit.group(1).lower()
            words = command_words(seg)
            if any(changes_files(name, args) for name, args in words):
                return refuse(g)
            if re.search(r'>>?\s*["\']?(?:\.[\\/])?(' + names + r')[\\/]', seg, re.I) or re.search(
                    r'>>?\s*["\']?[\\/]?' + absolute, seg, re.I):
                return refuse(g)
            if any(name in COPIES for name, _ in words):
                tokens = re.findall(r'"[^"]+"|\'[^\']+\'|\S+', seg)
                last = tokens[-1].strip('"\'') if tokens else ""
                if guarded(last) or re.match(r'(?:\.[\\/])?(' + names + r')[\\/]', last, re.I):
                    return refuse(g)
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
