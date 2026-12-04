
from pathlib import Path
import yaml

PROJECT_DIR = Path(__file__).resolve().parent
yaml_file = PROJECT_DIR / "dataset" / "data.yaml"

with open(yaml_file, "r") as file:
    data = yaml.safe_load(file)

dataset_path = (yaml_file.parent / data.get("path", ".")).resolve()

class_count = data["nc"]
splits = {
    "TRAIN": data["train"],
    "VALID": data["val"],
    "TEST": data["test"]
}

image_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

total_errors = 0

for split_name, image_path in splits.items():

    image_folder = (dataset_path / image_path).resolve()
    label_folder = image_folder.parent / "labels"

    errors = 0
    checked = 0

    print(f"\nChecking {split_name}...")

    for image_file in image_folder.iterdir():

        if image_file.suffix.lower() not in image_extensions:
            continue

        label_file = label_folder / (image_file.stem + ".txt")

        if not label_file.exists():
            print("Missing label:", image_file.name)
            errors += 1
            continue

        with open(label_file, "r") as file:
            lines = file.readlines()

        for line_number, line in enumerate(lines, start=1):

            if not line.strip():
                continue

            values = line.split()

            if len(values) != 5:
                print("Invalid annotation:", label_file.name, "line", line_number)
                errors += 1
                continue

            try:
                class_id = int(values[0])
                x, y, width, height = map(float, values[1:])
            except ValueError:
                print("Non-numeric annotation:", label_file.name, "line", line_number)
                errors += 1
                continue

            if not 0 <= class_id < class_count:
                print("Invalid class ID:", class_id, "in", label_file.name)
                errors += 1

            if not all(0 <= v <= 1 for v in [x, y, width, height]):
                print("Invalid coordinates:", label_file.name)
                errors += 1

            if width <= 0 or height <= 0:
                print("Invalid bounding box size:", label_file.name)
                errors += 1

        checked += 1

    print("Images checked:", checked)
    print("Errors:", errors)

    total_errors += errors

print("\n========== FINAL RESULT ==========")

if total_errors == 0:
    print("All checked annotations passed basic validation!")
else:
    print("Total annotation errors:", total_errors)
