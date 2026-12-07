"""news-image-20261207: copy the pre-rendered entry image to the output directory.

The image (entry.png, 1024x1024, 30 world-news stories from 6-7 December
2026: 19 dated 6 December, 11 dated 7 December) is rendered in this
repository by build_entry.py and shipped as a file. This program only
copies it, byte for byte, so the run is deterministic and needs no
network. Output directory: $MAKEFUN_OUTPUT_DIR, or /output.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote " + dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
