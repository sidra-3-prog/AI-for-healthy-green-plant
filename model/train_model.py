
import tensorflow as tf
import json
from pathlib import Path

# ==================================
# 1. Configuration
# ==================================


from pathlib import Path

# Automatically find the project root
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
DATASET_DIR = PROJECT_DIR / "dataset" / "split_final"

TRAIN_DIR = DATASET_DIR / "train"
VAL_DIR = DATASET_DIR / "val"
TEST_DIR = DATASET_DIR / "test"

# Verify paths
print("Project:", PROJECT_DIR)
print("Dataset:", DATASET_DIR)

print("TRAIN exists:", TRAIN_DIR.exists())
print("VAL exists:", VAL_DIR.exists())
print("TEST exists:", TEST_DIR.exists())

if not all([
    TRAIN_DIR.exists(),
    VAL_DIR.exists(),
    TEST_DIR.exists()
]):
    raise FileNotFoundError(
        "Dataset folders not found. Check split_final structure."
    )


IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 15
SEED = 42

# ==================================
# 2. Load datasets
# ==================================

train_ds = tf.keras.utils.image_dataset_from_directory(
    TRAIN_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int",
    seed=SEED
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    VAL_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int",
    seed=SEED
)

test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int",
    shuffle=False
)

# Save class names
class_names = train_ds.class_names
num_classes = len(class_names)

print("\nPlant classes:")
for name in class_names:
    print(name)

print("\nNumber of classes:", num_classes)

# Check that all datasets have the same classes
assert class_names == val_ds.class_names
assert class_names == test_ds.class_names

# Improve data loading performance
AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.prefetch(buffer_size=AUTOTUNE)
val_ds = val_ds.prefetch(buffer_size=AUTOTUNE)
test_ds = test_ds.prefetch(buffer_size=AUTOTUNE)

# ==================================
# 3. Build CNN model
# ==================================

model = tf.keras.Sequential([

    tf.keras.layers.Input(shape=(224, 224, 3)),

    # Normalize pixel values
    tf.keras.layers.Rescaling(1.0 / 255),

    # Data augmentation
    tf.keras.layers.RandomFlip("horizontal"),
    tf.keras.layers.RandomRotation(0.1),

    # First convolution block
    tf.keras.layers.Conv2D(
        32, (3, 3), activation="relu"
    ),
    tf.keras.layers.MaxPooling2D((2, 2)),

    # Second convolution block
    tf.keras.layers.Conv2D(
        64, (3, 3), activation="relu"
    ),
    tf.keras.layers.MaxPooling2D((2, 2)),

    # Third convolution block
    tf.keras.layers.Conv2D(
        128, (3, 3), activation="relu"
    ),
    tf.keras.layers.MaxPooling2D((2, 2)),

    # Classification layers
    tf.keras.layers.Flatten(),

    tf.keras.layers.Dense(128, activation="relu"),

    tf.keras.layers.Dropout(0.5),

    tf.keras.layers.Dense(
        num_classes,
        activation="softmax"
    )
])

# ==================================
# 4. Compile model
# ==================================

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# ==================================
# 5. Train model
# ==================================

callbacks = [
    tf.keras.callbacks.EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True
    )
]

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS,
    callbacks=callbacks
)

# ==================================
# 6. Evaluate model
# ==================================

test_loss, test_accuracy = model.evaluate(test_ds)

print("\nTest accuracy:", test_accuracy)
print("Test loss:", test_loss)

# ==================================
# 7. Save model and classes
# ==================================

save_dir = Path("model/saved_model")
save_dir.mkdir(parents=True, exist_ok=True)

model.save(save_dir / "flora_model.keras")

with open(save_dir / "class_names.json", "w") as file:
    json.dump(class_names, file, indent=4)

print("\nModel saved successfully!")

# ==================================
# 6. Evaluate model
# ==================================

import matplotlib.pyplot as plt
import numpy as np

# Evaluate model on test dataset
test_loss, test_accuracy = model.evaluate(test_ds)

print("\n========== TEST RESULTS ==========")
print("Test accuracy:", round(test_accuracy * 100, 2), "%")
print("Test loss:", round(test_loss, 4))

# ==================================
# 7. Plot training history
# ==================================

plt.figure(figsize=(12, 5))

# Accuracy graph
plt.subplot(1, 2, 1)
plt.plot(history.history["accuracy"], label="Training Accuracy")
plt.plot(history.history["val_accuracy"], label="Validation Accuracy")
plt.title("Model Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()
plt.grid(True)

# Loss graph
plt.subplot(1, 2, 2)
plt.plot(history.history["loss"], label="Training Loss")
plt.plot(history.history["val_loss"], label="Validation Loss")
plt.title("Model Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("training_results.png")
plt.show()

print("\nTraining graphs saved successfully!")
