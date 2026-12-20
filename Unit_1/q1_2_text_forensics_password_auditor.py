# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 1 | Question Number: 1.2
"""Text-forensics report and five-rule password policy auditor."""

import string


def clean_word(token: str) -> str:
    """Strip punctuation from a token while retaining alphanumeric content."""
    return token.strip(string.punctuation).lower()


def mask_email(token: str) -> str:
    """Return a privacy-safe preview of one email-like token."""
    local, separator, domain = token.partition("@")
    if not separator or not local or not domain:
        return token
    return f"{local[:1]}{'*' * max(2, len(local) - 1)}@{domain}"


def mask_phone(token: str) -> str:
    """Mask a phone token except for its final four digits."""
    digits = "".join(character for character in token if character.isdigit())
    if len(digits) < 10:
        return token
    return f"{'*' * (len(digits) - 4)}{digits[-4:]}"


def password_rules(password: str) -> dict[str, bool]:
    """Evaluate the required five password rules."""
    return {
        "Length is at least 10": len(password) >= 10,
        "Contains uppercase and lowercase letters": (
            any(character.isupper() for character in password)
            and any(character.islower() for character in password)
        ),
        "Contains a digit": any(character.isdigit() for character in password),
        "Contains a symbol": any(
            not character.isalnum() and not character.isspace()
            for character in password
        ),
        "Contains no spaces": not any(character.isspace() for character in password),
    }


def main() -> None:
    """Collect text and display the analysis."""
    paragraph = input("Enter a multi-word paragraph: ").strip()
    password = input("Enter a candidate password: ")

    raw_tokens = paragraph.split()
    words = [clean_word(token) for token in raw_tokens]
    words = [word for word in words if word]
    sentence_count = sum(paragraph.count(mark) for mark in ".!?")
    if paragraph and sentence_count == 0:
        sentence_count = 1

    upper = sum(character.isupper() for character in paragraph)
    lower = sum(character.islower() for character in paragraph)
    digits = sum(character.isdigit() for character in paragraph)
    spaces = sum(character.isspace() for character in paragraph)
    special = len(paragraph) - upper - lower - digits - spaces
    palindromes = [
        word for word in words if len(word) > 1 and word == word[::-1]
    ]
    reversed_words = [word[::-1] for word in words]

    masked_contacts = []
    for token in raw_tokens:
        bare_token = token.strip(string.punctuation)
        if "@" in bare_token:
            masked_contacts.append(mask_email(bare_token))
        elif sum(character.isdigit() for character in bare_token) >= 10:
            masked_contacts.append(mask_phone(bare_token))

    print("\n=== Text Forensics Report ===")
    print(f"Words: {len(words)}")
    print(f"Sentences: {sentence_count}")
    print(
        "Characters - "
        f"uppercase: {upper}, lowercase: {lower}, digits: {digits}, "
        f"special: {special}, spaces: {spaces}"
    )
    print(f"Palindrome words: {palindromes or 'None'}")
    print(f"Reversed words: {', '.join(reversed_words) or 'None'}")
    print(f"Masked contact preview: {', '.join(masked_contacts) or 'None detected'}")

    rules = password_rules(password)
    score = sum(rules.values())
    print("\n=== Password Policy Audit ===")
    for description, passed in rules.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {description}")
    print(f"Password strength score: {score}/5")


if __name__ == "__main__":
    main()
