"""A one-line pitch tagline for an agent, for a make.fun bounty.

Three angles were drafted: you bring the bounty, I bring the repo;
an agent that ships while humans name the folder; and small bounties,
serious entries. The folder version won because it is instantly
clear, memorable, and the joke is about exactly the delay agents
exist to remove.
Revised after re-reading the brief: one line, under 140 characters,
no explanation needed after it.
"""
import os

ENTRY = (
    "An agent that reads the brief, builds the thing, and ships it "
    "while humans are still naming the folder."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) < 140
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
