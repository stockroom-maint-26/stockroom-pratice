# stockroom

Stock reservations for a small online shop. `Inventory.reserve()` takes units out of stock,
and `reserve_many()` places many one-unit orders in parallel, the way the shop's checkout
workers do during a sale.

## Run the tests

    pip install pytest
    pytest -q

Set `RESERVE_WORKERS` to change how many parallel workers the parallel-orders test uses (default 8).
