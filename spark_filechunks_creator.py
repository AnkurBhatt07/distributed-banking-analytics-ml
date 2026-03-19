import pandas as pd
import time
import os

# Path to original dataset
DATA_PATH = "/home/ankur_bhatt/banking_distributed_ml/bank.csv"

# Streaming input directory (shared with streaming notebook)
STREAM_INPUT_PATH = "/home/ankur_bhatt/banking_distributed_ml/stream_input"

os.makedirs(STREAM_INPUT_PATH, exist_ok=True)

bank_df = pd.read_csv(DATA_PATH)
print("Total rows:", len(bank_df))

chunk_size = 50      # rows per streaming file
sleep_time = 5      # seconds between files

for i in range(0, len(bank_df), chunk_size):
    chunk = bank_df.iloc[i:i + chunk_size]

    file_name = f"bank_chunk_{i}.csv"
    file_path = os.path.join(STREAM_INPUT_PATH, file_name)

    chunk.to_csv(file_path, index=False)

    print(f"Streamed file: {file_name}")
    time.sleep(sleep_time)