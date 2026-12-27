import os

TEXT = "hi, your mug here. refill me? you said 'five minutes' at noon. it's 3pm. five minutes has grown up and started a family."


def validate(text):
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip() == text, "entry must not be padded"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    return text


def main():
    validate(TEXT)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
