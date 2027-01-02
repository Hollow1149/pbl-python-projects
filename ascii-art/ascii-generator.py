import math
import os
from pathlib import Path

import numpy as np
from blessed import Terminal
from numpy import asarray
from numpy.typing import NDArray
from PIL import Image

term = Terminal()

TERMINAL_WIDTH = next(iter(os.get_terminal_size()))
TERMINAL_HEIGHT = list(os.get_terminal_size())[1]
TERMINAL_CELL_HEIGHT: int = term.get_cell_height_and_width()[0]
TERMINAL_CELL_WIDTH: int = term.get_cell_height_and_width()[1]

terminal_char_aspect_ratio: float = TERMINAL_CELL_WIDTH / TERMINAL_CELL_HEIGHT


def convert_into_ascii(image_source: Path, invert: bool = False) -> None:
    try:
        if not image_source.is_file():
            raise FileNotFoundError(image_source)

        with Image.open(image_source) as im:
            image_aspect_ratio: float = im.width / im.height

            # Calculate the width and height by selecting the min between terminal_height/width
            # and calculated width/height while accouting for the terminal character aspect ratio
            adjusted_width: int = min(
                TERMINAL_WIDTH,
                int(TERMINAL_HEIGHT * image_aspect_ratio / terminal_char_aspect_ratio),
            )
            adjusted_height: int = min(
                TERMINAL_HEIGHT,
                int(TERMINAL_WIDTH * terminal_char_aspect_ratio / image_aspect_ratio),
            )

            im = im.convert("RGB")

            # Resize the image according to the calculated width and height
            im = im.resize((adjusted_width, adjusted_height))

            # print("Successfully Loaded Image!")
            # print(f"Image size: {im.size[0]} x {im.size[1]}")

            # Convert the "im" object into an array containing RGB values as int
            im_array: NDArray[np.uint8] = np.array(asarray(im))

            # Create a brightness matrix with average of RGB tuple
            # brightness_matrix = np.mean(im_array, axis=2, dtype=np.uint8)
            brightness_matrix = np.dot(im_array, [0.21, 0.72, 0.07]).astype(np.uint8)

            if invert:
                brightness_matrix = 255 - brightness_matrix

            # Create a ascii_image_matrix with empty string values having same size as brightness_matrix
            ascii_image_matrix = np.full(im_array.shape[:2], "")

            brightness_characters: str = (
                '`^",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$'
            )
            brightness_characters = " .;coPO?@■"

            # 0->255 0->64
            # Calculate brightness ratio to map 0->255 down to 0->64
            brightness_ratio: float = (len(brightness_characters) - 1) / 255

            for i in range(brightness_matrix.shape[0]):
                for j in range(brightness_matrix.shape[1]):
                    brightness: int = math.floor(
                        brightness_matrix[i][j] * brightness_ratio
                    )
                    ascii_image_matrix[i][j] = brightness_characters[brightness]

            for i in range(ascii_image_matrix.shape[0]):
                for j in range(ascii_image_matrix.shape[1]):
                    print(ascii_image_matrix[i][j], end="")

                print()
            # print(ascii_image_matrix)

    except FileNotFoundError:
        print("Error! File Not Found")

    except OSError as e:
        print(f"Unable to open file: {e}")


def main() -> None:
    image_path: Path = Path("assets/original-1.webp").expanduser().resolve()

    convert_into_ascii(image_path, bool(0))


if __name__ == "__main__":
    main()
