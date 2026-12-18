# SPDX-License-Identifier: MIT
"""Deny Everything: The Cat on the Keyboard.

Ships the finished 1024x1024 picture as entry.png beside this file and
copies it, byte for byte, to /output/entry.png using only the standard
library, so every run produces identical output.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):  # fall back to the working directory
        src = os.path.join(os.getcwd(), "entry.png")
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(src, "/output/entry.png")
    except OSError:
        os.makedirs("output", exist_ok=True)
        shutil.copyfile(src, os.path.join("output", "entry.png"))


if __name__ == "__main__":
    main()
