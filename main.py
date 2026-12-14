import os

# Late excuse entry, version 5 (champion): one line, 160 characters or fewer.
ENTRY = "My neighbor asked me to watch her soup for five minutes at 8:40; at 9:15 she returned with bread and said, \"See? Lunch handled.\""

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
