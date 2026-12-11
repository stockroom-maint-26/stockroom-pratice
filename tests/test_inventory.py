import os

from stockroom import Inventory, reserve_many

WORKERS = int(os.environ.get("RESERVE_WORKERS", "8"))


def test_reserve_reduces_stock():
    inv = Inventory({"lamp": 3})
    assert inv.reserve("lamp", 2) is True
    assert inv.available("lamp") == 1


def test_reserve_refuses_when_short():
    inv = Inventory({"lamp": 1})
    assert inv.reserve("lamp", 2) is False
    assert inv.available("lamp") == 1


def test_parallel_orders_never_oversell():
    inv = Inventory({"lamp": 10})
    sold = reserve_many(inv, "lamp", orders=20, workers=WORKERS)
    assert sold == 10
    assert inv.available("lamp") == 0
