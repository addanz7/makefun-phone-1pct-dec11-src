"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt and prints it.
"""

import os

ENTRY = "At 1%, I became a hostage negotiator whispering 'don't you dare' to my phone — which chose that exact moment to install an update."


def main():
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
