"""Optional print version, run from this directory."""

import sys
from pathlib import Path
from subprocess import run

files = "result color sample words rates".split()
output = "proof.pdf"
if "--budget" in sys.argv:
    files = "budget recursion constant transfer anchor pair-budget sharp limit equality".split()
    output = "budget.pdf"
if "--depth" in sys.argv:
    files = "depth threshold peak excess depth-endpoints".split()
    output = "depth.pdf"
src = [Path(f + ".md").read_text() for f in files]
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        output,
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=24mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(src),
    text=True,
    check=True,
)
