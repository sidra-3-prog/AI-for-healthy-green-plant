
from pathlib import Path

folder = Path("dataset/PlantVillage")

print("DATASET STRUCTURE:")

if not folder.exists():
    print("Original dataset not found!")
else:
    for item in list(folder.iterdir())[:15]:
        print(item.name, "->", "Folder" if item.is_dir() else "File")

    images = list(folder.rglob("*.jpg"))
    images += list(folder.rglob("*.jpeg"))
    images += list(folder.rglob("*.png"))

    print("\nTotal images found:", len(images))

    print("\nFirst 5 images:")
    for img in images[:5]:
        print(img)
