import pandas as pd
from datasets import Dataset, Audio, DatasetDict
import os

# 1. Configuration
METADATA_FILE = "dataset/metadata.csv"
AUDIO_FOLDER = "dataset/audio"
PROCESSED_DIR = "dataset/processed_hf"

def prepare_dataset():
    print(">>> Loading metadata...")
    df = pd.read_csv(METADATA_FILE)
    
    df['audio'] = df['audio_file'].apply(lambda x: os.path.join(AUDIO_FOLDER, x))
    
    df = df.rename(columns={"original_code": "sentence"})
    
    df = df[['audio', 'sentence']]
    
    print(">>> Creating Dataset object...")
    dataset = Dataset.from_pandas(df)
    

    dataset = dataset.cast_column("audio", Audio(sampling_rate=16000))
    
    # 6. Split Train/Test (90% Train, 10% Test)
    dataset_split = dataset.train_test_split(test_size=0.1, seed=42)
    
    # 7. Save to disk
    print(f">>> Saving processed dataset to {PROCESSED_DIR}...")
    dataset_split.save_to_disk(PROCESSED_DIR)
    
    print("\n>>> SUCCESS! Dataset ready for training.")
    print(f"    Training Samples: {len(dataset_split['train'])}")
    print(f"    Testing Samples:  {len(dataset_split['test'])}")
    print("    Sample 0:", dataset_split['train'][0])

if __name__ == "__main__":
    prepare_dataset()