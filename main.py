"""Reproduce the competition entry image from its base64 source.

This script reads entry.png.b64, which sits in the same directory as the
script, decodes the base64 text back into PNG bytes, and writes those
bytes to /output/entry.png. Running it twice always produces the exact
same file: there are no timestamps, no randomness, and no network access.
The decoded bytes are written unchanged, so the output is the entry
image itself.
"""

import base64
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png.b64")

    with open(source_path, "r", encoding="ascii") as handle:
        encoded_text = handle.read()

    # The base64 file is a single line, but stripping whitespace keeps the
    # decode robust if the file is ever wrapped.
    image_bytes = base64.b64decode("".join(encoded_text.split()))

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as handle:
        handle.write(image_bytes)


if __name__ == "__main__":
    main()
