import numpy as np, time
x = np.random.rand(1_000_000)
t = time.time(); s1 = sum(v*v for v in x); t1 = time.time() - t
t = time.time(); s2 = (x*x).sum(); t2 = time.time() - t
print(f"loop {t1:.3f}s vs numpy {t2:.5f}s")

A = np.arange(12).reshape(3, 4)
print(A - A.mean(axis=0))      # broadcasting: subtract column means
print(A[:, 1:3], A[A > 5])     # slicing and boolean masks