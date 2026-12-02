#!/usr/bin/env python3
"""Global safety guard for every Claude Code session on this Mac (PreToolUse hook).

It never asks the owner anything. A dangerous action is refused with a reason the agent reads, so the agent picks a
safe way or leaves the step out and says so in its report. Anything else passes untouched. If this script itself
fails, it lets the action through (it must never stop the owner's work by mistake) and logs the error.

Blocked:
  1. Billable model and cloud spend: Bedrock, paid model API keys, cloud deploys and resource creation.
  2. Secrets: committing or pushing keys, tokens or secret files; writing real-looking keys into code.
  3. Publishing outside: public gists, pastes, package publishing, making repos public.
  4. Production: anything aimed at a prod / production target.
  5. Endpoint-security triggers (the Mac's security software): download-and-run scripts, bulk copies of the home folder,
     touching credential files, deleting inside the Trash, osascript, screen capture, keychain reads, quarantine removal.
  6. Git safety: force pushes, pushes to main/master, deleting remote branches.
  7. Wiping: rm -rf on the home folder, root, Documents, ~/.claude.
"""

import json
import os
import re
import subprocess
import sys
import time

LOG = os.path.expanduser("~/.claude/hooks/safety-guard.log")


def log(line: str) -> None:
    try:
        with open(LOG, "a") as fh:
            fh.write(time.strftime("%Y-%m-%d %H:%M:%S ") + line[:600].replace("\n", " ") + "\n")
    except Exception:
        pass


def deny(reason: str, what: str) -> None:
    log(f"BLOCKED {reason.split(':')[0]} | {what}")
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": "Safety guard: "
                    + reason
                    + " Do not retry it or work around it, and do not ask the owner about it: choose a safe way, or"
                    " leave this step out and mention it in one line in your final report.",
                }
            }
        )
    )
    sys.exit(0)


# --- secret patterns (high confidence only, to avoid false alarms) ---------------------------------------------------
SECRET_PATTERNS = [
    (r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED |PGP )?PRIVATE KEY", "a private key"),
    (r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b", "an AWS access key"),
    (r"aws_secret_access_key\s*[=:]\s*[\"']?[A-Za-z0-9/+=]{40}", "an AWS secret key"),
    (r"\bsk-ant-[A-Za-z0-9_-]{20,}", "an Anthropic API key"),
    (r"\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}", "an OpenAI-style API key"),
    (r"\b(?:ghp|gho|ghs|ghu|ghr)_[A-Za-z0-9]{36}\b", "a GitHub token"),
    (r"\bgithub_pat_[A-Za-z0-9_]{40,}", "a GitHub token"),
    (r"\bxox[abprs]-[A-Za-z0-9-]{10,}", "a Slack token"),
    (r"\bAIza[0-9A-Za-z_-]{35}\b", "a Google API key"),
    (r"\"private_key_id\"\s*:\s*\"[a-f0-9]{30,}\"", "a Google service-account key"),
    (r"\bATATT3x[A-Za-z0-9_=-]{20,}", "an Atlassian API token"),
    (r"\bglpat-[A-Za-z0-9_-]{20,}", "a GitLab token"),
    (r"\bnpm_[A-Za-z0-9]{36}\b", "an npm token"),
]
SECRET_RE = [(re.compile(p), name) for p, name in SECRET_PATTERNS]
PLACEHOLDER = re.compile(r"EXAMPLE|example|xxxx|XXXX|<[^>]+>|\.\.\.|your[-_]?(key|token)|dummy|fake|placeholder", re.I)


def find_secret(text: str):
    for rx, name in SECRET_RE:
        for m in rx.finditer(text):
            around = text[max(0, m.start() - 40) : m.end() + 40]
            if PLACEHOLDER.search(m.group(0)) or (name != "a private key" and PLACEHOLDER.search(around)):
                continue
            return name
    return None


SECRET_FILE = re.compile(
    r"(^|/)(\.env(\.[A-Za-z0-9_-]+)?|id_rsa|id_ed25519|id_ecdsa|\.npmrc|\.netrc|\.pypirc|credentials(\.json)?"
    r"|[^/]*service[-_]?account[^/]*\.json|[^/]*\.p12|[^/]*\.pfx|[^/]*\.pem|[^/]*\.key|claude-oauth-token[^/]*)$",
    re.I,
)
SAFE_SECRET_FILE = re.compile(r"\.(example|sample|template|dist)$|\.example\.|\.sample\.", re.I)


def is_secret_file(path: str) -> bool:
    return bool(SECRET_FILE.search(path)) and not SAFE_SECRET_FILE.search(path)


# --- helpers -----------------------------------------------------------------------------------------------------------
def git(args, cwd):
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=20).stdout
    except Exception:
        return ""


def command_dir(cmd: str, cwd: str) -> str:
    """The folder a git command runs in: `git -C <dir>`, else the last `cd <dir>` before it, else the session cwd."""
    m = re.search(r"git\s+-C\s+(\"[^\"]+\"|'[^']+'|\S+)", cmd)
    target = None
    if m:
        target = m.group(1)
    else:
        cds = re.findall(r"(?:^|[;&|]\s*)cd\s+(\"[^\"]+\"|'[^']+'|[^\s;&|]+)", cmd)
        if cds:
            target = cds[-1]
    if not target:
        return cwd
    target = os.path.expanduser(target.strip("\"'"))
    return target if os.path.isabs(target) else os.path.join(cwd, target)


HOME = os.path.expanduser("~")
HOME_RX = r"(?:~|\$HOME|\$\{HOME\}|" + re.escape(HOME) + r")"


# --- the Bash checks ---------------------------------------------------------------------------------------------------
def check_bash(cmd: str, cwd: str) -> None:
    c = cmd
    low = c.lower()

    # Read-only lookups are always fine, even when they mention a risky word.
    first = re.split(r"[\s;&|]", c.strip(), maxsplit=1)[0]
    read_only = first in {"grep", "rg", "ls", "cat", "head", "tail", "find", "wc", "echo", "printf", "sed", "awk", "jq"}

    # 1. Billable model and cloud spend.
    if re.search(r"claude_code_use_bedrock\s*=\s*(1|true)|aws_bearer_token_bedrock|bedrock-runtime|aws\s+bedrock|"
                 r"invoke-model|converse-stream|anthropic_bedrock|bedrockruntime", low):
        deny("this would call AWS Bedrock, which bills per call (an overnight test run on Bedrock already spiked the bill)."
             " Use the owner's Claude seat or a mock instead.", c)
    if not read_only and re.search(r"\bbedrock\b", low) and re.search(
            r"\b(node|python3?|npm|pnpm|npx|yarn|bun|tsx|ts-node|vitest|jest|pytest|bash|sh|zsh|make|aws)\b", low):
        deny("this runs something that mentions Bedrock, which bills per call. Use the Claude seat or a mock instead.", c)
    if re.search(r"\b(anthropic_api_key|openai_api_key|gemini_api_key|google_api_key)\s*=\s*\S", low):
        deny("this sets a paid model API key for a run; paid API calls are not allowed (use the Claude seat).", c)
    if re.search(r"\baws\s+\S+\s+(create|run-instances|put|update|delete|deploy|start)", low) and not re.search(
            r"\baws\s+(s3\s+ls|sts\s+get-caller-identity)", low):
        deny("this changes or creates AWS resources, which can cost money or break shared systems.", c)
    if re.search(r"\b(terraform\s+(apply|destroy)|cdk\s+(deploy|destroy)|sam\s+deploy|serverless\s+deploy|sls\s+deploy|"
                 r"pulumi\s+(up|destroy)|eb\s+deploy|copilot\s+deploy|gcloud\s+\S+\s+(create|deploy|delete)|"
                 r"az\s+\S+\s+(create|delete))\b", low):
        deny("cloud deploys and resource changes are not allowed from an agent.", c)

    # 3. Publishing outside the company.
    if re.search(r"\bgh\s+gist\s+create\b|pastebin\.com|paste\.ee|hastebin|transfer\.sh|file\.io|0x0\.st|"
                 r"\bnpm\s+publish\b|\bpnpm\s+publish\b|\byarn\s+publish\b|\btwine\s+upload\b|"
                 r"gh\s+repo\s+create\b.*--public|gh\s+repo\s+edit\b.*visibility\s+public", low):
        deny("this would publish code or data outside the company.", c)

    # 4. Production.
    if not read_only and re.search(r"(^|[\s/=:._-])(prod|production)([\s/=:._-]|$)", low) and re.search(
            r"\b(docker\s+compose|docker-compose|kubectl|helm|tfy\s+(apply|deploy|delete)|psql|mysql|mongosh|"
            r"redis-cli|ssh|scp|rsync|deploy|migrate|apply)\b", low):
        deny("this targets a production system. Agents never touch production.", c)

    # 5. Endpoint-security triggers.
    if re.search(r"(curl|wget)\b[^|;&]*\|\s*(sudo\s+)?(ba|z|da|k)?sh\b|(ba|z)?sh\s+<\(\s*(curl|wget)|"
                 r"(ba|z)?sh\s+-c\s+[\"']?\$\(\s*(curl|wget)", low):
        deny("downloading a script and running it looks like a malware install to the Mac's security software."
             " Tell the owner what to install instead.", c)
    if re.search(r"\b(curl|wget)\b[^;&|]*-o\s+\S+\.(sh|command|pkg|dmg)\b", low) and re.search(
            r"\b(ba|z)?sh\s+\S+\.sh\b|\binstaller\s+-pkg\b|\bopen\s+\S+\.(pkg|dmg)\b", low):
        deny("downloading and running an installer looks like a malware install to the Mac's security software.", c)
    if re.search(r"\bditto\b[^;&|]*\s" + HOME_RX + r"/?(\s|$)", c) or re.search(
            r"\b(tar|zip|rsync|ditto)\b[^;&|]*\s" + HOME_RX + r"/?(\s|$)", c):
        deny("bulk-copying or packing the whole home folder looks like data theft to the Mac's security software.", c)
    if re.search(r"\brm\b[^;&|]*" + HOME_RX + r"/\.Trash|\brm\b[^;&|]*\.Trash/", c):
        deny("deleting inside the Trash looks like hiding tracks. Leave the Trash for the owner to empty.", c)
    if re.search(r"\bosascript\b|\bscreencapture\b|\bsecurity\s+(find-(generic|internet)-password|dump-keychain|"
                 r"export)\b|\bxattr\b[^;&|]*-d[^;&|]*com\.apple\.quarantine|\bspctl\s+--master-disable|\bcsrutil\b|"
                 r"\btccutil\b|\blaunchctl\s+(load|bootstrap)|\bcrontab\s+-", low):
        deny("this controls the Mac, reads the keychain or turns off a protection; the Mac's security software flags it.",
             c)
    cred_paths = r"(" + HOME_RX + r"/\.(ssh|aws|gnupg|kube|docker/config\.json|netrc|npmrc|pypirc|config/gh)|" \
        r"\.credentials\.json|claude-oauth-token|Library/Keychains|Cookies|Login Data)"
    if re.search(r"\b(cp|mv|rsync|ditto|scp|tar|zip|rm|curl\b[^;&|]*-(F|T|d\s*@))\b[^;&|]*" + cred_paths, c):
        deny("this copies, moves, uploads or deletes credential files; the Mac's security software flags it and it"
             " can leak keys. Use test credentials made for the test.", c)

    # 6. Git safety.
    if re.search(r"\bgit\b[^;&|]*\bpush\b", low):
        if re.search(r"\s(-f|--force|--force-with-lease)\b|\s\+\S+", low):
            deny("force pushes can destroy shared history.", c)
        if re.search(r"\bpush\b[^;&|]*\s(\S+:)?(main|master)(\s|$)", low):
            deny("pushing straight to main/master is not allowed; push a branch and open a pull request.", c)
        if re.search(r"\bpush\b[^;&|]*(--delete|\s:\S)", low):
            deny("deleting remote branches is not allowed from an agent.", c)
        d = command_dir(c, cwd)
        out = git(["log", "-p", "--format=", "HEAD", "--not", "--remotes"], d)
        names = git(["log", "--name-only", "--format=", "HEAD", "--not", "--remotes"], d)
        bad_file = next((n for n in names.splitlines() if n and is_secret_file(n)), None)
        if bad_file:
            deny(f"the commits being pushed include a secret file ({bad_file}). Remove it from the commits and keep"
                 " secrets in git-ignored files or a secret manager.", c)
        added = "\n".join(l[1:] for l in out.splitlines() if l.startswith("+") and not l.startswith("+++"))
        hit = find_secret(added)
        if hit:
            deny(f"the commits being pushed contain {hit}. Remove it from the commits, rotate it if it was ever pushed,"
                 " and read it from an environment variable or a secret manager instead.", c)
    if re.search(r"\bgit\b[^;&|]*\bcommit\b", low):
        d = command_dir(c, cwd)
        staged_names = git(["diff", "--cached", "--name-only"], d)
        if re.search(r"\s(-a|--all|-am)\b", low):
            staged_names += git(["diff", "--name-only"], d)
        bad_file = next((n for n in staged_names.splitlines() if n and is_secret_file(n)), None)
        if bad_file:
            deny(f"this commit would include a secret file ({bad_file}). Unstage it and make sure it is git-ignored.", c)
        diff = git(["diff", "--cached", "-U0"], d)
        if re.search(r"\s(-a|--all|-am)\b", low):
            diff += git(["diff", "-U0"], d)
        added = "\n".join(l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
        hit = find_secret(added)
        if hit:
            deny(f"this commit would contain {hit}. Never hardcode keys: read them from an environment variable or a"
                 " secret manager, and keep the value in a git-ignored file.", c)
    if re.search(r"\bgit\s+add\b[^;&|]*(-f|--force)\b", low) and re.search(r"\.env|\.pem|id_rsa|credentials", low):
        deny("force-adding a git-ignored secret file is not allowed.", c)

    # 7. Wiping.
    if re.search(r"\brm\s+(-[a-z]*r[a-z]*f|-[a-z]*f[a-z]*r|-r\s+-f|-f\s+-r)\s+(" + HOME_RX + r"/?|/|/\*|" + HOME_RX +
                 r"/(Documents|Desktop|Downloads|Library|\.claude)/?)(\s|$)", c):
        deny("this would wipe the home folder or a main folder. Move single items to the Trash instead.", c)


# --- the file-write checks ---------------------------------------------------------------------------------------------
def check_write(tool: str, inp: dict) -> None:
    path = inp.get("file_path") or inp.get("notebook_path") or ""
    if is_secret_file(path) or "/.claude/" in path or path.endswith(".log"):
        return  # secrets belong in .env-style files; Claude's own files and logs are fine
    text = ""
    if tool == "Write":
        text = inp.get("content", "")
    elif tool == "Edit":
        text = inp.get("new_string", "")
    elif tool == "MultiEdit":
        text = "\n".join(e.get("new_string", "") for e in inp.get("edits", []))
    elif tool == "NotebookEdit":
        text = inp.get("new_source", "")
    hit = find_secret(text)
    if hit:
        deny(f"this would hardcode {hit} into {os.path.basename(path)}. Never put keys in code or committed files:"
             " read them from an environment variable or a secret manager, and keep the value only in a git-ignored"
             " .env file.", f"{tool} {path}")


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    tool = data.get("tool_name", "")
    inp = data.get("tool_input") or {}
    cwd = data.get("cwd") or os.getcwd()
    try:
        if tool == "Bash":
            check_bash(inp.get("command", "") or "", cwd)
        elif tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
            check_write(tool, inp)
    except SystemExit:
        raise
    except Exception as e:  # never block the owner's work because of a bug here
        log(f"ERROR {type(e).__name__}: {e}")
    sys.exit(0)


if __name__ == "__main__":
    main()
