import time
import torch
from transformers import T5ForConditionalGeneration, T5Tokenizer
import os
import sys

local_model_path = "./saved_t5_grammar_model"
remote_model_id = "AventIQ-AI/t5-grammar-correction"

try:
    # Check if local model exists
    if os.path.exists(local_model_path):
        print(f"Loading model from local path: {local_model_path}")
        model = T5ForConditionalGeneration.from_pretrained(local_model_path)
        tokenizer = T5Tokenizer.from_pretrained(local_model_path)
    else:
        print(f"Local path not found. Downloading model from: {remote_model_id}")
        model = T5ForConditionalGeneration.from_pretrained(remote_model_id)
        tokenizer = T5Tokenizer.from_pretrained(remote_model_id)

        # Automatically save for next time
        os.makedirs(local_model_path, exist_ok=True)
        print(f"Saving downloaded model to {local_model_path}")
        model.save_pretrained(local_model_path)
        tokenizer.save_pretrained(local_model_path)

    if torch.cuda.is_available():
        device = "cuda"       # Use NVIDIA GPU
    elif torch.backends.mps.is_available():
        device = "mps"        # Use Apple Metal GPU (for macOS)
    else:
        device = "cpu"        # Default fallback

    model = model.to(device)

    print("Model and tokenizer are ready for use.")

except Exception as e:
    print(f"Error while loading model: {e}")
    sys.exit(1)

def batch_correct(sentences, batch_size=8):
    corrected = []
    for i in range(0, len(sentences), batch_size):
        # Add checkpoint every 80 sentences
        print(f"Processed {i} sentences...")
        batch = sentences[i:i+batch_size]
        inputs = ["correct grammar: " + s for s in batch]
        enc = tokenizer(inputs, return_tensors="pt", truncation=True, padding=True).to(device)
        outputs = model.generate(**enc, max_length=128, num_beams=1, early_stopping=True)
        corrected.extend(tokenizer.batch_decode(outputs, skip_special_tokens=True))
    return corrected

input_file = sys.argv[1]
with open(input_file) as f:
    sentences = [line.strip() for line in f if line.strip()]

print(f"Processing {len(sentences)} sentences...")
start = time.time()
corrected_sentences = batch_correct(sentences)


with open("output.txt", "w") as f:
    f.write("\n".join(corrected_sentences))

print("Completed grammar correction.")
end = time.time()

print(f"Time taken: {end - start:.2f} seconds")
