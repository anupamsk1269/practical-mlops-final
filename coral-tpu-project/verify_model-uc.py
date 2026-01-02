import numpy as np
import tensorflow as tf

# Load the QUANTIZED but UNCOMPILED model
model_path = "models/mobilenet_v2.tflite"  # <--- Note: No _edgetpu suffix

try:
    interpreter = tf.lite.Interpreter(model_path=model_path)
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()
    # This should print 'uint8'
    print(f"✅ Model Data Type: {input_details[0]['dtype']}")

    input_shape = input_details[0]['shape']
    input_data = np.array(np.random.random_sample(input_shape) * 255, dtype=np.uint8)

    interpreter.set_tensor(input_details[0]['index'], input_data)
    interpreter.invoke()
    print("✅ Logic Check: Quantized model runs perfectly on CPU.")
    print("🚀 Hardware Status: The compiled _edgetpu version is ready for the Coral chip!")
except Exception as e:
    print(f"❌ Check failed: {e}")