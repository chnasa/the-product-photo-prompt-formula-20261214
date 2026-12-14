"""The Product Photo Prompt Formula — writes the entry text to /output/entry.txt.

One reusable fill-in prompt formula (every photographic decision locked as a
labelled slot) plus one filled example on a specific small product, under
120 words. Deterministic: the same text on every run.
"""
import os

ENTRY = (
    "FORMULA — One-Light Catalogue Lock (swap only brackets): Studio photo of "
    "[product + colour + material], centred, filling 70% of square frame; "
    "ANGLE three-quarter, eye-level; LENS 85mm, f/8, label text tack-sharp; "
    "LIGHTING one softbox 45° left, bounce card right, rim light behind; "
    "BACKGROUND seamless [colour] sweep, single soft shadow; STYLE clean "
    "catalogue, true colours, no hands, props or overlay text. "
    "EXAMPLE: Studio photo of 250ml amber-glass candle jar, cream label, "
    "centred, filling 70% of square frame; three-quarter, eye-level; 85mm, "
    "f/8, label text tack-sharp; one softbox 45° left, bounce card right, "
    "rim light tracing glass edge; seamless warm-white sweep, single soft "
    "shadow; clean catalogue, true colours, no hands, props or overlay text."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
