import os

ENTRY = """Alibi turns running late into a boss-ready excuse in one tap.

Pick how late you are and the tone — funny, believable, or formally sorry — and Alibi writes a ready-to-send message matched to your calendar and commute, so a 12-minute slip never sounds like a two-hour saga.

• One-tap excuses for work, school, and meetings
• Preview and tweak before you send
• Saved favourites for repeat offenders

Download Alibi today: be late, not speechless."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
