import os

# Late excuse entry, version 1: one line, 160 characters or fewer.
ENTRY = "The receptionist said \"Take a seat\" at 8:50, so I did, in the wrong waiting room, with great confidence, until 9:30."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
