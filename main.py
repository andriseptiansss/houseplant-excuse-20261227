import os

TEXT = "I'm not dead, I'm on strike until you explain why your cousin watered me once in nine days with a shot glass of flat Sprite."

assert 1 <= len(TEXT) <= 200

out_dir = "/output" if os.path.isdir("/output") else "."
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")

print(f"{out_path}: {len(TEXT)} chars")
