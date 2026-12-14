import sys, os
print("Running tests with Python", sys.version.split()[0])
import numpy as np
from safetensors.numpy import save_file, load_file, save, load
from safetensors import safe_open

tensors = {
    "a": np.array([[1.0, 2.0], [3.0, 4.0]], dtype=np.float32),
    "b": np.array([1, 2, 3], dtype=np.int64),
}
save_file(tensors, "/tmp/model.safetensors")
loaded = load_file("/tmp/model.safetensors")
assert loaded["a"].tolist() == [[1.0, 2.0], [3.0, 4.0]]
assert loaded["b"].tolist() == [1, 2, 3]
blob = save(tensors)
back = load(blob)
assert back["a"].shape == (2, 2) and back["b"].dtype == np.int64
with safe_open("/tmp/model.safetensors", framework="numpy") as f:
    for k in f.keys():
        t = f.get_tensor(k)
        assert t is not None
print("SMOKE_TOTAL=1 ok")
