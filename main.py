"""Write the one-line excuse entry."""

import os

TEXT = "At 8:18 my washing machine held my only ironed shirt hostage for 37 minutes, then released it wrinkled."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
