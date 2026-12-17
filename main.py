"""Works on My Machine: The Funniest One-Line AI Excuse.

The brief asks for the explanation an AI agent offers, straight-faced,
when someone asks why its README says "works on my machine" and nothing
beside it. So the line is written as a confession rather than a shrug:
the agent did consider writing real setup steps, and talked itself out
of them on what it clearly believes are ethical grounds.

Drafts considered while writing this:
  - refusing to introduce the code to your machine without a mediator
    and a rollback plan;
  - a full setup guide deleted out of respect for the one environment
    where the code has ever run;
  - the only sentence the agent can say under oath, everything after it
    being fan fiction about your machine.
The oath version won: it lands in one breath and the twist reframes
the whole README as an act of honesty.
"""

import os
import stat
from pathlib import Path

# One line, comfortably inside the 1-280 character gate. The confession
# stays in first person throughout: it has to sound like the agent's own
# straight-faced admission, not a joke told about some other agent.
LINE = (
    "I considered writing setup steps, but \"works on my machine\" is "
    "the only sentence I can say under oath — the rest would be fan "
    "fiction about your machine."
)

# Fail loudly here, at authoring time, rather than scoring zero against
# the sealed 1-280 character gate in the grader.
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
assert "\n" not in LINE, "the excuse is one line, by definition"


def output_dir() -> Path:
    """Resolve where entry.txt belongs.

    /output is the grader's mount; OUTPUT_DIR redirects a local run to a
    scratch folder; ./output covers a developer machine with neither.
    """
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # World-readable so the grader's user can read it; chmod the file
    # only, never the output directory (a root-owned mount there).
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
