import os

# Late excuse entry, version 4: one line, 160 characters or fewer.
ENTRY = "My daughter hid one shoe at 8:05 and ransomed it for two pancakes; I paid, but she demanded a tip."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
