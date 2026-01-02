from flask import Flask, request, jsonify
import onnxruntime as ort
from transformers import AutoTokenizer
import numpy as np

app = Flask(__name__)

# Load tokenizer and ONNX session once
tokenizer = AutoTokenizer.from_pretrained("cardiffnlp/twitter-roberta-base-sentiment")
session = ort.InferenceSession("models/roberta.onnx")

@app.route("/predict", methods=["POST"])
def predict():
    text = request.json.get("text", "")
    inputs = tokenizer(text, return_tensors="np")
    
    # ONNX expects specific input names
    onnx_inputs = {
        "input_ids": inputs["input_ids"],
        "attention_mask": inputs["attention_mask"]
    }
    
    outputs = session.run(None, onnx_inputs)
    # Perform softmax or simple argmax to get sentiment
    prediction = int(np.argmax(outputs[0]))
    
    return jsonify({"sentiment": prediction, "text": text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)