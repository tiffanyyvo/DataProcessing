# main.py

from db import InMemoryDB


def print_result(label: str, value):
    # Just a helper to match the "null" wording from the assignment
    pretty = "null" if value is None else value
    print(f"{label}: {pretty}")


def example_scenarios():
    db = InMemoryDB()

    print("=== Example 1: commit flow ===")

    # get("A") -> null
    print_result("get('A') before anything", db.get("A"))

    # put("A", 5) without transaction -> should raise
    try:
        db.put("A", 5)
    except RuntimeError as e:
        print(f"put('A', 5) without transaction -> ERROR: {e}")

    # begin_transaction, put, get should still see null (uncommitted)
    db.begin_transaction()
    db.put("A", 5)
    print_result("get('A') inside transaction after put(5)", db.get("A"))

    # update value inside transaction
    db.put("A", 6)
    db.commit()

    # now committed
    print_result("get('A') after commit", db.get("A"))

    # extra commit / rollback -> errors
    try:
        db.commit()
    except RuntimeError as e:
        print(f"commit() with no transaction -> ERROR: {e}")

    try:
        db.rollback()
    except RuntimeError as e:
        print(f"rollback() with no transaction -> ERROR: {e}")

    print("\n=== Example 2: rollback flow ===")

    # no transaction
    try:
        db.put("B", 10)
    except RuntimeError as e:
        print(f"put('B', 10) without transaction -> ERROR: {e}")

    db.begin_transaction()
    db.put("B", 10)

    # trying to start another transaction should fail
    try:
        db.begin_transaction()
    except RuntimeError as e:
        print(f"begin_transaction() while already in one -> ERROR: {e}")

    print_result("get('B') inside transaction", db.get("B"))

    # rollback should discard changes
    db.rollback()
    print_result("get('B') after rollback", db.get("B"))


if __name__ == "__main__":
    example_scenarios()
