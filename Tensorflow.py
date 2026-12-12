
import tensorflow as tf

print("TensorFlow version:", tf.__version__)

print("\nAvailable devices:")

for device in tf.config.list_physical_devices():
    print(device)

print("\nTensorFlow is working successfully!")
