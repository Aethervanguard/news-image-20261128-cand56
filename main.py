# Entry program for news-image-20261128 (Python 3.13, standard library only).
# The front page image is built ahead of time and shipped in this repository
# as entry.png; this program copies it to the output directory the grader
# names through MAKEFUN_OUTPUT_DIR. It makes no network requests and writes
# the same bytes on every run, so two runs produce identical output.
import os
import shutil
import sys


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
