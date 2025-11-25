import os

# Folder path
folder_path = r"D:\Toyota Gazoo Racing\SML Project\data"
output_file = os.path.join(folder_path, "output_preview.txt")

# Open output file for writing
with open(output_file, "w", encoding="utf-8") as out_f:
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        # Only process files (ignore directories)
        if os.path.isfile(file_path):
            out_f.write(f"--- {filename} ---\n")
            print(f"--- {filename} ---")
            
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    # Read first 5 lines
                    lines = [next(f).rstrip("\n") for _ in range(5)]
                    for line in lines:
                        print(line)
                        out_f.write(line + "\n")
            except (StopIteration, UnicodeDecodeError):
                # Handles short or non-text files gracefully
                pass
            
            # Add blank line between files
            print()
            out_f.write("\n")

print(f"\n✅ Preview written to: {output_file}")
