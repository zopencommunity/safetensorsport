# Patches for the safetensors z/OS port

- `zos.patch` — upstream source changes (dev-dependency removal, tempfile
  persist() signature) applied during the LoP build.
- `py_src/` — the pure-Python package sources (from bindings/python/py_src).
- `wheel_builder.py` — assembles the wheel from the linked .so.
- `smoke_test.py` — check-phase smoke test (numpy round-trip).
