import numpy as np
import tensorflow as tf

# Load your compiled model
model_path = "models/mobilenet_v2_edgetpu.tflite"

try:
    # We use the standard interpreter. 
    # Note: On a Mac, it will run on the CPU because you don't have the TPU chip.
    interpreter = tf.lite.Interpreter(model_path=model_path)
    interpreter.allocate_tensors()

    # Check input requirements (MobileNet expects 224x224x3)
    input_details = interpreter.get_input_details()
    print(f"Model Input Shape: {input_details[0]['shape']}")
    print(f"Model Input Type: {input_details[0]['dtype']}")

    # Create fake "image" data (Uint8 0-255)
    input_data = np.array(np.random.random_sample(input_details[0]['shape']) * 255, dtype=np.uint8)

    # Run a test "prediction"
    interpreter.set_tensor(input_details[0]['index'], input_data)
    interpreter.invoke()

    print("✅ Success! The edge-compiled model is valid and runnable.")
except Exception as e:
    print(f"❌ Verification failed: {e}")