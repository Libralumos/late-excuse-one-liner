import os

LINE = "My bed staged a sit-in this morning, and by the time I negotiated my release, rush hour had already won."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
