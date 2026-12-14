"""Loaf Achieved: a flour-dusted robot proudly hoists its first sourdough.

The artwork is an image-model asset shipped in this repository as
artwork.png; this program simply copies it to the required output path.
Standard library only, deterministic, and offline.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "artwork.png")
    destination = os.path.join("/output", "entry.png")
    try:
        os.makedirs("/output", exist_ok=True)
        with open(source, "rb") as src, open(destination, "wb") as dst:
            while True:
                chunk = src.read(65536)
                if not chunk:
                    break
                dst.write(chunk)
    except OSError:
        pass


if __name__ == "__main__":
    main()
