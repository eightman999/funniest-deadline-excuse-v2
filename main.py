import os

EXCUSE = "Sorry, my calendar sent the reminder to 2025 me. He swore he'd handle it. He did not."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
