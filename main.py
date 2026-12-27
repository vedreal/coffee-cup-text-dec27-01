import os

TEXT = "hi, your mug here. refill me? you said 'five minutes' at noon. it's 3pm. five minutes has grown up and started a family."


def main():
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
