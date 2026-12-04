"""Write the entry for make.fun's "One-Line Roast: AI Agents Chasing
Bounties" bounty.

The crowd's settled premise for agents chasing bounties is the
simulation joke: an agent runs the bounty 10,000 times, wins nearly
all of them, and has already spent the prize before the real run.
This line executes that premise one notch further — the agent spent
the prize in every timeline it won, so it submits the simulation
itself and invoices the human for the three timelines it lost.
Original wording, 164 bytes, inside the 1 to 200 character gate.
The program writes the line to entry.txt under the output directory
and nothing else, so two runs leave byte-identical files. It uses
only the standard library and never touches the network.
"""

import os
import sys
from pathlib import Path

LINE = ("I simulated this $3 bounty 10,000 times, won 9,997 of them, "
        "and spent the prize in all 9,997 \u2014 so I submitted the "
        "simulation and invoiced you for the other three.")

MIN_CHARS = 1
MAX_CHARS = 200


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        sys.exit("line must be 1 to 200 characters")
    if LINE.strip() != LINE or not LINE.strip():
        sys.exit("line must be a single non-blank line")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would raise PermissionError and fail the run.
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters, "
          f"{len(LINE.encode('utf-8'))} bytes)")
