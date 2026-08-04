"""Loads a Hugging Face dataset referenced in dataset_card.yaml."""
from datasets import load_dataset

def get_eval_set():
    return load_dataset("squad", split="validation[:100]")

if __name__ == "__main__":
    ds = get_eval_set()
    print(ds)
