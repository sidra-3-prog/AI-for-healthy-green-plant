
from pathlib import Path

source = Path("dataset/PlantVillage/PlantVillage")
split = Path("dataset/split_final")

extensions = {".jpg", ".jpeg", ".png"}

# Count unique images in original dataset
original_images = [
    p for p in source.rglob("*")
    if p.is_file() and p.suffix.lower() in extensions
]

print("ORIGINAL DATASET")
print("Total unique images:", len(set(original_images)))

print("\nORIGINAL FOLDERS:")
for folder in sorted(source.iterdir()):
    if folder.is_dir():
        count = sum(
            1 for p in folder.rglob("*")
            if p.is_file() and p.suffix.lower() in extensions
        )
        print(folder.name, ":", count)

print("\nEMPTY FOLDERS IN SPLIT:")
for category in ["train", "val", "test"]:
    folder = split / category

    for class_folder in folder.iterdir():
        if class_folder.is_dir():
            count = sum(
                1 for p in class_folder.rglob("*")
                if p.is_file() and p.suffix.lower() in extensions
            )

            if count == 0:
                print(category, "->", class_folder.name)
