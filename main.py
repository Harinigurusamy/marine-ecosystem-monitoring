import os

print("Step 1: Fix labels")
os.system("python scripts/fix_labels.py")

print("Step 2: Split dataset")
os.system("python scripts/split_dataset.py")

print("Step 3: Train model")
os.system("python scripts/train.py")

print("Step 4: Validate model")
os.system("python scripts/validate.py")