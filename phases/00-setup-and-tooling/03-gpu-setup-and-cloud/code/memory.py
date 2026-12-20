import torch

if torch.cuda.is_available():
    t = torch.cuda.get_device_properties(0).total_memory
    print(f"Memory ({t})")
    print(f"Largest model fit ({t / 2})")