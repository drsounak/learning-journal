import torch
a = torch.randn(1000, 1000)
b = torch.randn(1000, 1000)
c = a @ b
print(c.shape, c.mean().item(), torch.get_num_threads())