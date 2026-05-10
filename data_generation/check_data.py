from datasets import load_from_disk

# Load the dataset we just saved
dataset = load_from_disk("dataset/processed_hf")

print(">>> SUCCESS! Dataset loaded.")
print(f"    Train size: {len(dataset['train'])}")
print(f"    Test size:  {len(dataset['test'])}")

# Try to access the first audio sample (this triggered the error before)
print(">>> Attempting to decode audio...")
sample = dataset['train'][0]
print("    Audio Array Shape:", sample['audio']['array'].shape)
print("    Text:", sample['sentence'])