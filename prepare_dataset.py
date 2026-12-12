

import splitfolders
from pathlib import Path

input_folder = "dataset/PlantVillage/PlantVillage"
output_folder = "dataset/split_final"

classes = [
    p for p in Path(input_folder).iterdir()
    if p.is_dir()
]

print("Number of classes:", len(classes))

splitfolders.ratio(
    input_folder,
    output=output_folder,
    seed=42,
    ratio=(0.70, 0.15, 0.15)
)

print("Final dataset splitting completed!")
