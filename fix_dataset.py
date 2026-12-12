
from pathlib import Path
import shutil

source = Path("dataset/PlantVillage/PlantVillage")
nested = source / "PlantVillage"
backup = Path("dataset/PlantVillage_nested_backup")

if nested.exists() and not backup.exists():

    shutil.move(str(nested), str(backup))

    print("Nested folder moved to backup successfully!")

elif backup.exists():

    print("Backup already exists. No changes made.")

else:

    print("Nested folder not found.")

print("\nDataset folders:")

for folder in sorted(source.iterdir()):
    if folder.is_dir():
        print(folder.name)
