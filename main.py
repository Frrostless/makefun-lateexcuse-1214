import os

# Late excuse entry, version 2: one line, 160 characters or fewer.
ENTRY = "My sister called at 8:12 to ask if her dress looked blue; by 8:50 three relatives had voted and I had missed my bus."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
