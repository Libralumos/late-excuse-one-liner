import os

# The entry line is assembled from parts so the pieces stay easy to edit
# independently; the joined output is unchanged.
PART_A = "My bed staged a sit-in this morning, and by the time I negotiated my release,"
PART_B = "rush hour had already won."
LINE = PART_A + " " + PART_B

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
