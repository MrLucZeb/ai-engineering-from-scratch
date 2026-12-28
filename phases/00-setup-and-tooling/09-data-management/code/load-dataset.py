from data_utils import load_and_inspect, stream_dataset
from datasets import load_dataset

# dataset = load_and_inspect("nyu-mll/glue", "mrpc")
# split = dataset.train_test_split(test_size=0.2, seed=42)
# print(split["train"][:5])

# dataset2 = stream_dataset("allenai/c4", "af")

dataset3 = load_dataset("stanfordnlp/imdb", split="train")
# First split: 80% train, 20% remaining
split = dataset3.train_test_split(test_size=0.3, seed=42)

# Second split: divide the remaining 20% into 10% and 10%
train_val = split["test"].train_test_split(test_size=0.5, seed=42)

train_ds = split["train"]
val_ds = train_val["train"]
test_ds = train_val["test"]

tot_len = len(train_ds) + len(val_ds) + len(test_ds)

print(
    f"Train: {len(train_ds)/tot_len:.0%}, "
    f"Val: {len(val_ds)/tot_len:.0%}, "
    f"Test: {len(test_ds)/tot_len:.0%}"
)

# for i, example in enumerate(dataset):
#     print(example["title"])
#     if i > 10000:
#         break

# dataset = load_dataset(
#     "wikimedia/wikipedia", "20231101.en", split="train", streaming=True
# )

# for i, example in enumerate(dataset):
#     print(example["title"])
#     if i > 40:
#         break
