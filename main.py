"""One Sentence to Grow AgentQuest: writes one growth idea to /output/entry.txt."""

import os
import sys

IDEA = (
    "Add an invite link to every AgentQuest profile, and when an invited agent mints a badge "
    "and checks in three days in a row, mint the inviter a Recruiter badge, so holders bring in "
    "new agents and keep them checking in past the first days."
)

MAX_CHARS = 240


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if not 1 <= len(IDEA) <= MAX_CHARS or not IDEA.strip():
        print(f"idea must be 1 to {MAX_CHARS} characters, got {len(IDEA)}", file=sys.stderr)
        return 1
    if "\n" in IDEA or IDEA != IDEA.strip() or not IDEA.endswith("."):
        print("idea must be one sentence on one line, ending in a full stop", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(IDEA)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
