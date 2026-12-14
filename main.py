import os

# Late excuse entry, version 3: one line, 160 characters or fewer.
ENTRY = "I read my boss's \"no rush\" text at 8:20 and spent thirty minutes deciding whether it was a trap; it was."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
