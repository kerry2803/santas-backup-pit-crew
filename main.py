import os

ENTRY = "Pit Crew — changes Vixen's four shoes in 11 seconds every Christmas Eve, then watches Santa's sleigh leave without him again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"
    assert len(ENTRY) <= 160
    assert "\n" not in ENTRY


if __name__ == "__main__":
    main()
