"""Fifth-snooze alarm-clock one-liner: writes the entry text to /output/entry.txt."""
import os

LINE = (
    "Snooze five. At 1:47 a.m. you searched 'how to become a morning person' "
    "and set me for 7:00. Ring six, I read it to the 9 a.m."
)
MAX_CHARS = 139


def guard(text):
    """Reject anything the sealed gate would refuse: over cap, multi-line, blank."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry text must be non-blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line with no trailing newline")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry text must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    text = guard(LINE)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
