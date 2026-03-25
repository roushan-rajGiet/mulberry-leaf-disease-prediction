import os
from PIL import Image

input_dir = r"C:\Users\rajro\OneDrive\Desktop\MLD1archive\Mulberry Data"
output_dir = r"C:\Users\rajro\OneDrive\Desktop\compressed_mulberry_data"  # new folder

target_size = (224, 224)
jpeg_quality = 85

for root, _, files in os.walk(input_dir):
    for file in files:
        if file.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            input_path = os.path.join(root, file)

            rel_path = os.path.relpath(root, input_dir)
            save_dir = os.path.join(output_dir, rel_path)
            os.makedirs(save_dir, exist_ok=True)

            output_file = os.path.splitext(file)[0] + ".jpg"
            output_path = os.path.join(save_dir, output_file)

            try:
                img = Image.open(input_path).convert("RGB")
                img = img.resize(target_size)
                img.save(output_path, "JPEG", quality=jpeg_quality, optimize=True)
                print(f"Saved: {output_path}")
            except Exception as e:
                print(f"Error processing {input_path}: {e}")