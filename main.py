import os

# One sentence, one idea: a time-gated Dawn badge for early check-ins.
# Output must be 1-240 UTF-8 characters, written to entry.txt.

SENTENCE = (
    "Add a Dawn badge that can only be minted by checking in within the "
    "first hour after the daily reset, so chasing it turns an early-morning "
    "check-in into a daily habit and grows both check-ins and badge mints."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(path)


if __name__ == "__main__":
    main()
