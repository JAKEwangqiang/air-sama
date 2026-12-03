"""Apakah semua air sama? — one line, in Indonesian, straight to the point."""

import os


def line():
    """Return the entry line."""
    # Same H2O, very different jobs: tea, flood, and an ex's regret.
    return "Tidak. Air keran, air hujan, dan air mata: sama-sama basah, bedanya satu bikin teh, satu bikin banjir, satu bikin mantan menyesal."


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = line()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
