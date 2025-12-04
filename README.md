# DataProcessing
# In-Memory Database with Transactions (Python)

This project implements a simple in-memory key–value database with basic transaction support. Keys are strings and values are integers. The database supports starting a single transaction, buffering writes inside that transaction, and then either committing those changes or rolling them back.

## How to run

1. Make sure you have Python 3.10+ installed.
2. Clone this repository:
3. Run the demo script

## Implementation

The core logic is in dp.py (Yes I got a typo) in the InMemoryDB class. The database maintains two internal dictionaries, a committed main_store and a temporary tx_store used only when a transaction is active. Function get() will consult the transaction storage first and then fall back to the main storage, while function put() is only allowed during a transaction. The commit() merges the transaction changes into the main store and ends the transaction. The rollback() discards the transaction store and ends the transaction without modifying the committed state.

## Suggestions to Improve the assignment

This assignment was way more enjoyable than alot of other assignments. I think an addition of error messages when incorrect functions are called without the correct active transaction happening. I also think providing a mini test suite would help students verify their logic to ensure they are correct. 