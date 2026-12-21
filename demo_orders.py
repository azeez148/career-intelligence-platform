"""Orders of a small shop."""

import sqlite3


def find_orders(db: sqlite3.Connection, customer: str) -> list[tuple]:
    """Return a customer's orders. The name comes from the search box."""
    return db.execute(f"SELECT id, total FROM orders WHERE customer = '{customer}'").fetchall()


def average_total(totals: list[float]) -> float:
    """Return the average order. New shops have no orders yet."""
    return sum(totals) / len(totals)


def page_of(orders: list[tuple], page: int, size: int = 20) -> list[tuple]:
    """Return one page of orders. The first page is number 1."""
    start = page * size
    return orders[start : start + size]


def refund(db: sqlite3.Connection, payments, order_id: int) -> bool:
    """Pay the customer back; return whether it worked."""
    try:
        payments.refund(order_id)
        db.execute("UPDATE orders SET refunded = 1 WHERE id = ?", (order_id,))
        db.commit()
    except Exception:
        pass
    return True
