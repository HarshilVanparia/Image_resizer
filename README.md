# Image Resizer

A Python script to resize images while maintaining their aspect ratio. The script supports various formats (JPEG, PNG, WEBP, BMP, TIFF, ICO) and handles image orientation and transparency. It also offers a high-quality resizing option with the `LANCZOS` filter.

## Features

- **Aspect Ratio Preservation**: Resizes images while maintaining their aspect ratio, preventing stretching or distortion.
- **Orientation Fix**: Automatically fixes image orientation based on EXIF data.
- **Multiple Output Formats**: Supports output in JPEG, PNG, WEBP, BMP, TIFF, and ICO formats.
- **Transparency Handling**: For JPEG output, transparent images are saved with a white background.
- **High-Quality Resizing**: Uses `Image.LANCZOS` for high-quality resampling.
- **User-Friendly Interface**: A simple GUI for selecting the image file and saving the resized image.
- **Optimized Saving**: For formats like PNG and WEBP, the script automatically optimizes the image for smaller file sizes.

## Requirements

- Python 3.x
- **Pillow** (Python Imaging Library) for image manipulation.
- **Tkinter** for file dialog (included with Python by default).

## To install Pillow, run:

- pip install Pillow

## Run the Script:
- python resize_image.py

## Select an Image: A dialog will appear for you to choose the image file.

## Enter Target Dimensions:

- Target Width: 800
- Target Height: 600

## Enter Output Format: (Optional)

- Output Format: JPEG

