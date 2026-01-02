import os
# Force TensorFlow to use the legacy Keras 2 engine. testing automation
os.environ["TF_USE_LEGACY_KERAS"] = "1"
import tensorflow as tf
import tensorflow_hub as hub

# 1. Load from TFHub
model_url = "https://tfhub.dev/google/imagenet/mobilenet_v2_100_224/classification/4"
model = tf.keras.Sequential([hub.KerasLayer(model_url)])
model.build([None, 224, 224, 3])

# 2. Convert to TFLite with Full Integer Quantization
converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]

# The Edge TPU requires specific 8-bit quantization
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
converter.inference_input_type = tf.uint8
converter.inference_output_type = tf.uint8

# We need a small "representative dataset" to tell the converter 
# the range of real-world data numbers.
def representative_dataset():
    for _ in range(100):
        data = tf.random.normal([1, 224, 224, 3])
        yield [data]

converter.representative_dataset = representative_dataset
tflite_model = converter.convert()

# 3. Save the TFLite file
with open('models/mobilenet_v2.tflite', 'wb') as f:
    f.write(tflite_model)