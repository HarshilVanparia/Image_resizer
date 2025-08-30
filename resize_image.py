from PIL import Image, ImageOps
import os
from tkinter import Tk, filedialog

def resize_image(input_path, target_width, target_height, output_format=None, output_path=None):
    """
    Resize image while maintaining aspect ratio, without stretching.
    Supports transparency, orientation, and high-quality resizing.
    """

    with Image.open(input_path) as img:
        # Handle EXIF orientation automatically
        img = ImageOps.exif_transpose(img)

        original_width, original_height = img.size
        aspect_ratio = original_width / original_height

        # Maintain aspect ratio
        if (target_width / target_height) > aspect_ratio:
            new_height = target_height
            new_width = int(target_height * aspect_ratio)
        else:
            new_width = target_width
            new_height = int(target_width / aspect_ratio)

        # Resize with high-quality resampling
        resized_img = img.resize((new_width, new_height), Image.LANCZOS)

        # Decide format
        if not output_format:
            output_format = img.format or "PNG"  # fallback to PNG

        # Default save name if not provided
        if not output_path:
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            output_path = f"{base_name}_resized.{output_format.lower()}"

        # Handle transparency for JPEG (force white background)
        if output_format.upper() == "JPEG" and resized_img.mode in ("RGBA", "LA"):
            background = Image.new("RGB", resized_img.size, (255, 255, 255))
            background.paste(resized_img, mask=resized_img.split()[-1])
            resized_img = background

        # Save with max quality
        save_params = {"quality": 95}
        if output_format.upper() in ["PNG", "WEBP"]:
            save_params["optimize"] = True

        resized_img.save(output_path, format=output_format, **save_params)

        print(f"\n✅ Resized image saved as: {output_path} ({output_format})")
        print(f"   Size: {new_width}x{new_height}")


if __name__ == "__main__":
    # Step 1: File picker
    root = Tk()
    root.withdraw()  # Hide root tkinter window
    input_file = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[("All Images", "*.jpg *.jpeg *.png *.bmp *.gif *.webp *.tiff *.ico *.heic *.jfif *.avif")]
    )

    if not input_file:
        print("No file selected. Exiting.")
        exit(1)

    # Step 2: Dimensions
    try:
        width = int(input("Enter target width: ").strip())
        height = int(input("Enter target height: ").strip())
    except ValueError:
        print("Invalid input. Exiting.")
        exit(1)

    # Step 3: Output format
    print("\nAvailable formats: JPEG, PNG, WEBP, BMP, TIFF, ICO")
    desired_format = input("Enter output format (default = same as input): ").strip().upper()
    if not desired_format:
        with Image.open(input_file) as img:
            desired_format = img.format or "PNG"

    # Step 4: Save location picker
    base_name = os.path.splitext(os.path.basename(input_file))[0]
    save_path = f"{base_name}_resized.{desired_format.lower()}"


    # Step 5: Resize & Save
    resize_image(input_file, width, height, desired_format, save_path)
