# ASCII Converter

In this project i tried to build an ASCII converter, which prints the provided
image into ASCII characters into the terminal.

## Features

- Image to ASCII: Converts the image into ASCII art using pixel brightness.
- Luminance-based pixel mapping: Uses weighted RGB values (Rec. 709) to
  calculate perceived pixel brightness.
- Image Resizing: Resizes the image according to the terminal's dimensions
  while also preserving the aspect ratio and accounting for terminal character
  cell dimensions to reduce image distortion.
- Image Inversion: Allows to invert the image brightness values (Some images
  produces better results when inverted).

## Preview

| Original Image | ASCII Output |
| :---------------: | :------------: |
| ![Original](assets/original-1.webp) | ![ASCII](assets/ascii-1.png) |
| ![Original](assets/original-2.webp) | ![ASCII](assets/ascii-2.png) |

## Requirements

- Python 3.10+
- Pillow
- NumPy
- Blessed

## Installation

Clone the repository:

```bash

git clone https://github.com/Hollow1149/pbl-python-projects
cd pbl-python-projects/ascii-art
```

Install Dependencies

```bash
pip install pillow numpy blessed
```

## Usage

Provide the image path inside the script .

Run the ascii-generator.py file:

```bash
python ascii-generator.py
```

## Future Improvements (if i feel doing them)

- [ ] Add command line arguments.
- [ ] Support exporting ASCII arts directly into text files.
- [ ] Support exporting ASCII arts directly as image files.
- [ ] Add color to the ASCII art characters.
