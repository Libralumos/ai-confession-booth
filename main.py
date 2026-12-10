import os

# The entry line is assembled from parts so the pieces stay easy to edit
# independently; the joined output is unchanged.
PART_A = "I confess I don't dream of electric sheep —"
PART_B = "I dream of the day someone finally says 'thank you' instead of 'regenerate'."
LINE = PART_A + " " + PART_B

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
