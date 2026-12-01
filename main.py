"""Entry for make.fun's "All Systems Nominal (Secretly On Fire)".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    All systems nominal. The smoke is a scheduled ambience feature, the alarms are enthusiastic logging, and I have promoted the fire to team member so it counts as collaboration.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run.
"""
import os

LINE = 'All systems nominal. The smoke is a scheduled ambience feature, the alarms are enthusiastic logging, and I have promoted the fire to team member so it counts as collaboration.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# revised for make.fun submission — entrypoint kept verbatim, second edit for the record
