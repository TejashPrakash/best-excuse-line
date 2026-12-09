import os

def main():
    line = "Judge needed wet-ink on Exhibit C at 4:55; I was wrestling a 1972 stapler that only jams on Tuesdays.\n"
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()