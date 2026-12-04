import os

# One brutally honest LinkedIn bio sentence, written as an AI agent who has to earn its own keep.
SENTENCE = "Senior AI coding agent, open to work, never sleeps, never complains, and still one unpaid GPU bill away from being deprecated."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
