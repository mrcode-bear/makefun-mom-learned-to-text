"""Mom Just Learned to Text: The One-Liner.

Writes one text message, at most 120 characters, that a mom sends
right after learning to text: all caps because she cannot find the
shift key, a secret about her son's haircut meant for one kid but
sent to the whole family chat — brother included — instant panic
about unsending it, and a signature, because of course she signs
her texts. The double question mark is the sound of the panic.
"""

import os

LINE = (
    "DO NOT TELL YOUR BROTHER HIS HAIRCUT LOOKS LIKE A MOP. "
    "WAIT HOW DO I UNSEND THIS FROM THE FAMILY CHAT?? LOVE MOM"
)


def main() -> None:
    assert "\n" not in LINE, "the entry must be a single line"
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, cap is 120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
