from typing import Dict, Optional


class InMemoryDB:

    def __init__(self) -> None:
        # Committed state
        self._main_store: Dict[str, int] = {}
        # Uncommitted changes while a transaction is active
        self._tx_store: Optional[Dict[str, int]] = None
        self._in_transaction: bool = False

    def begin_transaction(self) -> None:
        # Start a new transaction. 
        # Only one transaction allowed at a time.
        if self._in_transaction:
            raise RuntimeError("Transaction already in progress")
        self._in_transaction = True
        self._tx_store = {}

    # Put a key/value pair into the database inside a transaction.
    def put(self, key: str, value: int) -> None:

        # Raises RuntimeError if there is no active transaction.
    
        if not self._in_transaction or self._tx_store is None:
            raise RuntimeError("No transaction in progress")
        if not isinstance(key, str):
            raise TypeError("Key must be a string")
        if not isinstance(value, int):
            raise TypeError("Value must be an int")
        self._tx_store[key] = value

    # Get the value for a key from the database.
    def get(self, key: str) -> Optional[int]:
        # If in a transaction, check the transaction store first. Otherwise (or if not found there), fall back to committed store.
        # If the key does not exist, return None (Python's 'null').
     
        if self._in_transaction and self._tx_store is not None:
            if key in self._tx_store:
                return self._tx_store[key]
        return self._main_store.get(key, None)

    # Commit the current transaction and applies all buffered changes to the main store and ends the transaction.
    def commit(self) -> None:
        
        
        # Raises RuntimeError if there is no active transaction.
        if not self._in_transaction or self._tx_store is None:
            raise RuntimeError("No transaction to commit")

        # Apply changes to the main store
        for key, value in self._tx_store.items():
            self._main_store[key] = value

        # End transaction
        self._tx_store = None
        self._in_transaction = False
    # Roll back the current transaction.
    def rollback(self) -> None:
        
        #Discards all buffered changes and ends the transaction.      
        if not self._in_transaction or self._tx_store is None:
            raise RuntimeError("No transaction to roll back")

       
        self._tx_store = None
        self._in_transaction = False
