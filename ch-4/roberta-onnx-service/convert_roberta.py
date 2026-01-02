import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

model_name = "cardiffnlp/twitter-roberta-base-sentiment"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

# Dummy input for the ONNX exporter to trace the graph
dummy_input = tokenizer("This MLOps course is great!", return_tensors="pt")

torch.onnx.export(
    model, 
    (dummy_input['input_ids'], dummy_input['attention_mask']),
    "models/roberta.onnx",
    input_names=['input_ids', 'attention_mask'],
    output_names=['output'],
    dynamic_axes={'input_ids': {0: 'batch_size', 1: 'sequence_length'},
                  'attention_mask': {0: 'batch_size', 1: 'sequence_length'}},
    opset_version=12
)
print("✅ RoBERTa converted to ONNX successfully!")