# Support Ticket Analyzer

## Project Overview

Support Ticket Analyzer is a lightweight Python command-line application that automatically classifies English customer complaints and support tickets received by a restaurant. It assigns each ticket to a category using simple, case-insensitive keyword matching.

## Features

- Accepts a single English support ticket from the terminal.
- Classifies the ticket into one of four categories: Billing, Order Issue, Delivery Issue, or General.
- Matches keywords regardless of letter case.
- Resolves tickets that match several categories by returning the highest-priority category.
- Rejects empty or whitespace-only input and asks the user to try again.

## Requirements

- Python 3.13 (other Python 3 versions are likely to work)
- No third-party dependencies; only the Python standard library is used.

## How to Run

From the project root directory:

```bash
source .venv/bin/activate   # optional: activate the virtual environment
python main.py
```

Type a support ticket and press Enter. The program prints the category and exits.

## Classification Rules

Categories are checked in the following priority order. The first category with a matching keyword is returned.

| Priority | Category       | Keywords                     |
|----------|----------------|------------------------------|
| 1        | Billing        | refund, payment, charge      |
| 2        | Order Issue    | missing, wrong item          |
| 3        | Delivery Issue | late, delay, delivery        |
| 4        | General        | Any valid input with no keyword match |

Matching is case-insensitive.

## Example Usage

```text
$ python main.py
Enter a support ticket: I need a refund
Category: Billing
```

```text
$ python main.py
Enter a support ticket:    
Input cannot be empty. Please try again.
Enter a support ticket: My delivery is late and I want a refund
Category: Billing
```

| Input                                     | Category       |
|-------------------------------------------|----------------|
| I need a refund                           | Billing        |
| My drink is missing                       | Order Issue    |
| My delivery is late                       | Delivery Issue |
| Hello there                               | General        |
| REFUND PLEASE                             | Billing        |
| My delivery is late and I want a refund   | Billing        |

## Limitations

- Keywords are matched as substrings, so they can match inside other words (for example, "late" matches "chocolate" or "plate", and "charge" matches "recharge").
- There is no understanding of context or negation (for example, "I do not need a refund" is still classified as Billing).
- Only the exact phrase "wrong item" is recognized; variations such as "wrong order" or "incorrect item" fall into General.
- Only English input is supported.
- The program classifies one ticket per run.
