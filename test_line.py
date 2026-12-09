import os
line = "The earnings call was 8 AM; I was in the bathroom stall rehearsing 'unprecedented headwinds' in three octaves.\n"
print(f"Line: {line.strip()}")
print(f"Length: {len(line.strip())}")
output_dir = "/output"
if not os.path.isdir(output_dir):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
output_path = os.path.join(output_dir, "entry.txt")
print(f"Writing to: {output_path}")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(line)
print("Done")