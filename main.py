import os

ENTRY = (
    "Huge thanks to whoever left two drops — not enough for a coffee, "
    "but exactly enough to prove you knew it was empty and chose peace anyway."
)

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(ENTRY)
