"""Support Ticket Analyzer: classify restaurant support tickets by keyword."""

# Categories in priority order (highest first). The first match wins.
CATEGORY_RULES = [
    ("Billing", ["refund", "payment", "charge"]),
    ("Order Issue", ["missing", "wrong item"]),
    ("Delivery Issue", ["late", "delay", "delivery"]),
]

DEFAULT_CATEGORY = "General"


def classify_ticket(ticket):
    """Return the category for a ticket based on case-insensitive keyword matching."""
    text = ticket.lower()
    for category, keywords in CATEGORY_RULES:
        for keyword in keywords:
            if keyword in text:
                return category
    return DEFAULT_CATEGORY


def main():
    while True:
        ticket = input("Enter a support ticket: ").strip()
        if ticket:
            break
        print("Input cannot be empty. Please try again.")

    category = classify_ticket(ticket)
    print(f"Category: {category}")


if __name__ == "__main__":
    main()
