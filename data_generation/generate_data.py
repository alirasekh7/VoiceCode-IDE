import os
import re
import asyncio
import pandas as pd
import edge_tts
from datasets import load_dataset
from speech_map import get_python_to_speech_map

# 1. SETUP
OUTPUT_DIR = "dataset/audio"
METADATA_FILE = "dataset/metadata.csv"
os.makedirs(OUTPUT_DIR, exist_ok=True)

VOICES = [
    "en-US-GuyNeural", 
    "en-US-JennyNeural", 
    "en-GB-RyanNeural",
    "en-AU-NatashaNeural"
]

def text_to_spoken(code_line):
    """Converts code symbols to spoken English using our map."""
    spoken = code_line
    mapping = get_python_to_speech_map()
    for pattern, replacement in mapping.items():
        spoken = re.sub(pattern, replacement, spoken)
    return " ".join(spoken.split())

async def generate_dataset():
    print(">>> Loading CodeSearchNet dataset (Parquet version)...")
    
    dataset = load_dataset("claudios/code_search_net", "python", split="train", streaming=True, trust_remote_code=True)
    
    data_rows = []
    count = 0
    target_lines = 5000 

    print(">>> Processing code and generating audio...")
    
    for sample in dataset:
        # We check for 'func_code_string' (original) or 'code' (common in Parquet)
        code_block = sample.get('func_code_string') or sample.get('code') or sample.get('whole_func_string')
        
        if not code_block:
            print(f"Skipping sample {count}: No code column found. Keys: {sample.keys()}")
            continue

        lines = code_block.split('\n')
        
        for line in lines:
            clean_line = line.strip()
            
            # Filter: Skip comments, empty lines, or lines that are too long/short
            if len(clean_line) < 10 or len(clean_line) > 100 or clean_line.startswith('#'):
                continue
            
            # Convert to spoken text
            spoken_text = text_to_spoken(clean_line)
            
            # Assign a voice
            voice = VOICES[count % len(VOICES)]
            filename = f"sample_{count}.wav"
            filepath = os.path.join(OUTPUT_DIR, filename)
            
            # Generate Audio (Async)
            try:
                communicate = edge_tts.Communicate(spoken_text, voice)
                await communicate.save(filepath)
                
                # Add to metadata
                data_rows.append({
                    "audio_file": filename,
                    "original_code": clean_line,
                    "spoken_text": spoken_text,
                    "voice": voice
                })
                
                count += 1
                print(f"Generated {count}: {clean_line[:30]}...")
            except Exception as e:
                print(f"Error generating audio for line {count}: {e}")
            
            if count >= target_lines:
                break
        
        if count >= target_lines:
            break

    # Save Metadata
    if data_rows:
        df = pd.DataFrame(data_rows)
        df.to_csv(METADATA_FILE, index=False)
        print(f"\n>>> SUCCESS! Generated {count} samples in {METADATA_FILE}")
    else:
        print("\n>>> FAILED: No data rows were generated.")

if __name__ == "__main__":
    asyncio.run(generate_dataset())