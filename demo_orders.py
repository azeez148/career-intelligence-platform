"""Orders of a small shop."""

import sqlite3


def find_orders(db: sqlite3.Connection, customer: str) -> list[tuple]:
    """Return a customer's orders. The name comes from the search box."""
    return db.execute("SELECT id, total FROM orders WHERE customer = ?", (customer,)).fetchall()


def average_total(totals: list[float]) -> float:
    """Return the average order, or 0 for a shop without orders."""
    return sum(totals) / len(totals) if totals else 0.0


def page_of(orders: list[tuple], page: int, size: int = 20) -> list[tuple]:
    """Return one page of orders. The first page is number 1."""
    if page < 1 or size < 1:
        raise ValueError("page and size must be at least 1")
    start = (page - 1) * size
    return orders[start : start + size]
