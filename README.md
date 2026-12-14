# safetensors port for z/OS

safetensors is Hugging Face's simple, safe tensor serialization format —
the standard container for model weights in LLM distributions.

This port provides the `safetensors` Python package for z/OS, built from
the Rust core (cross-compiled on an IBM LoP Linux machine with the IBM
cross rustc for s390x-ibm-zos) plus the pure-Python front end.

## z/OS specifics

- The Rust extension `_safetensors_rust.abi3.so` is cross-compiled on
  LoP and linked natively on z/OS with the IBM Open XL clang++.
- `memmap2` is replaced by a compatible stub that reads files into
  memory (z/OS mmap is not exposed to the Rust libc port).
- `tempfile` is replaced by a compatible stub (upstream tempfile pulls
  in rustix, which has no z/OS support).
- pyo3 0.30 is used via a z/OS overlay (libpython linked explicitly
  through the side-deck, rpath suppressed in favour of LIBPATH).

## Usage

```
. <install>/bin/safetensors-env.sh
python -c "from safetensors.numpy import save_file; import numpy as np; save_file({'a': np.zeros((2,2))}, 'm.safetensors')"
```
