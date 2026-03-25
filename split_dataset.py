import os
import shutil
import random

source_dir = r"C:\Users\rajro\OneDrive\Desktop\compressed_mulberry_data"
output_dir = r"C:\Users\rajro\OneDrive\Desktop\mulberry_dataset_split"

train_ratio = 0.70
val_ratio = 0.15
test_ratio = 0.15

random.seed(42)

classes = ["healthy", "leaf_rust", "leaf_spot"]

for cls in classes:
    class_dir = os.path.join(source_dir, cls)
    images = [f for f in os.listdir(class_dir) if f.lower().endswith((".jpg", ".jpeg", ".png"))]

    random.shuffle(images)

    total = len(images)
    train_count = int(total * train_ratio)
    val_count = int(total * val_ratio)
    test_count = total - train_count - val_count

    train_files = images[:train_count]
    val_files = images[train_count:train_count + val_count]
    test_files = images[train_count + val_count:]

    for split_name, split_files in [("train", train_files), ("val", val_files), ("test", test_files)]:
        split_folder = os.path.join(output_dir, split_name, cls)
        os.makedirs(split_folder, exist_ok=True)

        for file in split_files:
            src_path = os.path.join(class_dir, file)
            dst_path = os.path.join(split_folder, file)
            shutil.copy2(src_path, dst_path)

    print(f"{cls}: total={total}, train={len(train_files)}, val={len(val_files)}, test={len(test_files)}")

print("Dataset split completed successfully.")