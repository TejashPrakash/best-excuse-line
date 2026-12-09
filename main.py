import os

def main():
    line = "The earnings call was 8 AM; I was in the bathroom stall rehearsing 'unprecedented headwinds' in three octaves.\n"
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()