import os

EXCUSE = "Sorry it's late: my alarm quit, my bus ghosted me, and my laptop updated for six hours. I think they unionized."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
