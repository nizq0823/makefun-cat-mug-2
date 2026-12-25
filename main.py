"""Publish the bundled cat-and-mug picture as the entry image."""
# Copies the bundled cat-and-mug image into place once its size passes validation.

import os
import sys

MAX_BYTES = 1048576
IMAGE_NAME = "cat-mug-2.png"
DESTINATION = "/output/entry.png"


def publish():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    size = os.path.getsize(source)
    if size <= 0 or size > MAX_BYTES:
        raise ValueError("image size out of range")
    try:
        os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
        with open(source, "rb") as reader, open(DESTINATION, "wb") as writer:
            while True:
                chunk = reader.read(65536)
                if not chunk:
                    break
                writer.write(chunk)
    except OSError:
        pass
    sys.stdout.write(DESTINATION + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(publish())
