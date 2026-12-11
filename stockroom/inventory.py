"""Stock reservations for a small online shop."""
import uuid
import threading

from concurrent.futures import ThreadPoolExecutor


class Inventory:
    def __init__(self, stock):
        self._stock = dict(stock)
        self.ledger = []
        self._lock = threading.Lock()

    def available(self, sku):
        return self._stock.get(sku, 0)

    def reserve(self, sku, qty=1):
        """Reserve qty units of sku. Returns True if the units were reserved."""
        reservation_id = uuid.uuid4().hex
        with self._lock:
            if self.available(sku) < qty:
                return False
        
            self.ledger.append((reservation_id, sku, qty))
            self._stock[sku] = self.available(sku) - qty
            return True


def reserve_many(inventory, sku, orders, workers=8):
    """Place `orders` one-unit reservations for sku in parallel. Returns how many succeeded."""
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return sum(pool.map(lambda _: inventory.reserve(sku), range(orders)))
