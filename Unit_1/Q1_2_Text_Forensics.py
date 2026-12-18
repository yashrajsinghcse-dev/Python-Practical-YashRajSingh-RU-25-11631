# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 1
# Question: Q1.2
# Program: Text Forensics & Password Policy Auditor
# ============================================================
"""Text forensics analyzer and 5-rule password policy auditor.

Demonstrates string slicing, built-in string methods, masking techniques
for emails and phone numbers, and conditional policy scoring without
exposing the entered candidate password in the final report.
"""

from pathlib import Path
import re
import string

BASE_DIR = Path(__file__).resolve().parent


def clean_word(word: str) -> str:
    """Strip leading and trailing punctuation from a word."""
    return word.strip(string.punctuation)


def count_sentences(text: str) -> int:
    """Count sentences based on terminal punctuation marks (., !, ?)."""
    stripped = text.strip()
    if not stripped:
        return 0
    # Split on terminal punctuation followed by whitespace or end-of-string
    # so dots inside email addresses or domains are not miscounted.
    segments = [seg.strip() for seg in re.split(r"[.!?]+(?:\s+|$)", stripped) if seg.strip()]
    return max(len(segments), 1)


def mask_email(email: str) -> str:
    """Mask the local part of an email address while preserving domain info."""
    if "@" not in email:
        return email
    local_part, domain = email.split("@", 1)
    if len(local_part) <= 2:
        masked_local = local_part[0] + "*" * (len(local_part) - 1) if local_part else "*"
    else:
        masked_local = local_part[0] + "*" * (len(local_part) - 2) + local_part[-1]
    return f"{masked_local}@{domain}"


def mask_phone(phone: str) -> str:
    """Mask all digits of a phone number except the last 4 digits."""
    digits_only = "".join(ch for ch in phone if ch.isdigit())
    if len(digits_only) < 4:
        return "*" * len(phone)
    visible_tail = digits_only[-4:]
    masked_count = len(digits_only) - 4
    result = []
    hidden_so_far = 0
    for ch in phone:
        if ch.isdigit() and hidden_so_far < masked_count:
            result.append("*")
            hidden_so_far += 1
        else:
            result.append(ch)
    masked = "".join(result)
    # Fallback safeguard if formatting is unusual
    return masked if visible_tail in masked else "*" * masked_count + visible_tail


def mask_sensitive_text(text: str) -> str:
    """Mask emails and phone-like numbers found inside a paragraph."""
    email_pattern = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
    phone_pattern = re.compile(r"(?<!\w)(?:\+?\d[\d\-\s]{7,}\d)(?!\w)")

    masked = email_pattern.sub(lambda match: mask_email(match.group(0)), text)
    masked = phone_pattern.sub(lambda match: mask_phone(match.group(0)), masked)
    return masked


def analyze_paragraph(paragraph: str) -> dict:
    """Compute text forensics statistics for the supplied paragraph."""
    raw_tokens = paragraph.split()
    cleaned_words = [clean_word(token) for token in raw_tokens if clean_word(token)]

    uppercase_count = sum(1 for ch in paragraph if ch.isupper())
    lowercase_count = sum(1 for ch in paragraph if ch.islower())
    digit_count = sum(1 for ch in paragraph if ch.isdigit())
    space_count = sum(1 for ch in paragraph if ch == " ")
    special_count = sum(
        1 for ch in paragraph if not ch.isalnum() and not ch.isspace()
    )

    palindromes = []
    for word in cleaned_words:
        lowered = word.lower()
        # Check palindromes of length >= 2 using slicing reversal.
        if len(lowered) >= 2 and lowered == lowered[::-1]:
            if lowered not in [p.lower() for p in palindromes]:
                palindromes.append(word)

    reversed_words = [word[::-1] for word in cleaned_words]
    preview_source = mask_sensitive_text(paragraph.strip())
    masked_preview = (
        preview_source[:80] + "..." if len(preview_source) > 80 else preview_source
    )

    return {
        "word_count": len(cleaned_words),
        "sentence_count": count_sentences(paragraph),
        "total_chars": len(paragraph),
        "uppercase": uppercase_count,
        "lowercase": lowercase_count,
        "digits": digit_count,
        "special_symbols": special_count,
        "spaces": space_count,
        "palindromes": palindromes,
        "reversed_words": reversed_words,
        "masked_preview": masked_preview,
        "has_content": bool(paragraph.strip()),
    }


def evaluate_password(password: str) -> dict:
    """Audit a password against exactly 5 security policy rules."""
    rules = [
        (
            "Length is at least 10 characters",
            len(password) >= 10,
        ),
        (
            "Contains both uppercase and lowercase letters",
            any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
        ),
        (
            "Contains at least one digit (0-9)",
            any(ch.isdigit() for ch in password),
        ),
        (
            "Contains at least one special symbol",
            any(not ch.isalnum() and not ch.isspace() for ch in password),
        ),
        (
            "Contains no spaces",
            len(password) > 0 and (" " not in password) and not any(ch.isspace() for ch in password),
        ),
    ]

    score = sum(1 for _, passed in rules if passed)

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    elif score >= 1:
        strength = "Weak"
    else:
        strength = "Very Weak"

    # Never return or print the plain password text.
    masked_length = "*" * min(len(password), 16)
    return {
        "rules": rules,
        "score": score,
        "out_of": len(rules),
        "strength": strength,
        "length": len(password),
        "masked_repr": f"{masked_length} ({len(password)} chars)",
    }


def print_forensics_report(paragraph: str, stats: dict) -> None:
    """Display the formatted text forensics report."""
    print("\n" + "=" * 62)
    print("TEXT FORENSICS REPORT")
    print("=" * 62)
    if not stats["has_content"]:
        print("Notice: Empty paragraph received. Showing zeroed metrics.")
    print(f"Word Count             : {stats['word_count']}")
    print(f"Sentence Count         : {stats['sentence_count']}")
    print(f"Total Characters       : {stats['total_chars']}")
    print(f"Uppercase Characters   : {stats['uppercase']}")
    print(f"Lowercase Characters   : {stats['lowercase']}")
    print(f"Digits                 : {stats['digits']}")
    print(f"Special Symbols        : {stats['special_symbols']}")
    print(f"Spaces                 : {stats['spaces']}")

    pal_text = ", ".join(stats["palindromes"]) if stats["palindromes"] else "None"
    rev_text = (
        " ".join(stats["reversed_words"]) if stats["reversed_words"] else "None"
    )
    print(f"Palindrome Words       : {pal_text}")
    print(f"Reversed Words (slice) : {rev_text}")
    print(f"Masked Text Preview    : {stats['masked_preview'] or '(empty)'}")

    # Explicit demonstration of email and phone masking helpers.
    sample_email = "yash.singh@risu.edu.in"
    sample_phone = "+91-9876543210"
    print("\nMasking Demonstrations (built-in methods & slicing):")
    print(f"  Email Masking Example : {mask_email(sample_email)}")
    print(f"  Phone Masking Example : {mask_phone(sample_phone)}")
    if paragraph.strip():
        first_word = clean_word(paragraph.split()[0])
        print(f"  First Word Upper/Title: {first_word.upper()} / {first_word.title()}")
        print(f"  First 15 Chars Slice  : {paragraph[:15]!r}")


def print_password_report(audit: dict) -> None:
    """Display the formatted password policy audit without exposing plaintext."""
    print("\n" + "=" * 62)
    print("PASSWORD POLICY AUDIT REPORT")
    print("=" * 62)
    print(f"Password (Masked)      : {audit['masked_repr']}")
    for idx, (description, passed) in enumerate(audit["rules"], start=1):
        status = "PASS" if passed else "FAIL"
        print(f"  Rule {idx}: [{status}] {description}")
    print("-" * 62)
    print(f"Final Score            : {audit['score']} / {audit['out_of']}")
    print(f"Strength Classification: {audit['strength']}")
    print("=" * 62)


def main() -> None:
    """Run the interactive Text Forensics & Password Policy Auditor."""
    print("=" * 62)
    print("UNIT 1 - Q1.2: TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    try:
        paragraph = input("Enter a multi-word paragraph: ")
    except EOFError:
        paragraph = ""

    if not paragraph.strip():
        print("[Warning] Empty or whitespace-only paragraph entered.")

    try:
        password = input("Enter a candidate password (will stay masked in report): ")
    except EOFError:
        password = ""

    if password == "":
        print("[Warning] Empty password entered. Policy rules will mark it weak.")

    stats = analyze_paragraph(paragraph)
    audit = evaluate_password(password)

    print_forensics_report(paragraph, stats)
    print_password_report(audit)


if __name__ == "__main__":
    main()
