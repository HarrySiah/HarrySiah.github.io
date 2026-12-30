from pathlib import Path
from PIL import Image, ImageOps

# Define project directories
project_dir = Path(__file__).resolve().parent

input_dir = project_dir.parent / "website_gallery"
output_dir = project_dir / "images" / "gallery"

# Create the output directory
output_dir.mkdir(parents=True, exist_ok=True)

# Image optimisation settings
max_size = (1600, 1600)
quality = 85

# Supported file extensions
supported_extensions = {".jpg", ".jpeg", ".png", ".webp"}

# Process each photograph
for file in sorted(input_dir.iterdir()):

    if file.suffix.lower() not in supported_extensions:
        continue

    with Image.open(file) as img:

        # Correct image orientation
        img = ImageOps.exif_transpose(img)

        # Convert to RGB
        img = img.convert("RGB")

        # Resize while preserving aspect ratio
        img.thumbnail(max_size)

        # Remove image metadata
        img.info.clear()

        # Define the output filename
        output_file = output_dir / f"{file.stem}.webp"

        # Save the optimised image
        img.save(output_file, "WEBP", quality=quality)

        print(f"Converted: {file.name} -> {output_file.name}")

# ============================================================
# Calculate storage savings
# ============================================================

original_size = sum(
    file.stat().st_size
    for file in input_dir.iterdir()
    if file.is_file()
    and file.suffix.lower() in supported_extensions
)

optimised_size = sum(
    file.stat().st_size
    for file in output_dir.glob("*.webp")
)

reduction = (1 - optimised_size / original_size) * 100

print("\n===== Image Optimisation Summary =====")
print(f"Original size:  {original_size / 1024**2:.2f} MB")
print(f"Optimised size: {optimised_size / 1024**2:.2f} MB")
print(f"Size reduction: {reduction:.2f}%")