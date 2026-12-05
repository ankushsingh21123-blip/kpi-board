import random
import sqlite3

REGIONS = ["North", "South", "East", "West"]
PRODUCTS = [("Starter", 20.0), ("Plus", 45.0), ("Team", 120.0)]

SCHEMA = """
CREATE TABLE orders (
  id INTEGER PRIMARY KEY, month TEXT NOT NULL, region TEXT NOT NULL,
  product TEXT NOT NULL, units INTEGER NOT NULL, unit_price REAL NOT NULL,
  discount REAL NOT NULL DEFAULT 0
);
CREATE INDEX idx_orders_month ON orders(month);
"""


def build(n=600, seed=11):
    """In-memory SQLite database with synthetic orders."""
    rnd = random.Random(seed)
    con = sqlite3.connect(":memory:", check_same_thread=False)
    con.executescript(SCHEMA)
    rows = []
    for i in range(n):
        m = rnd.randint(1, 12)
        region = rnd.choice(REGIONS)
        name, price = rnd.choice(PRODUCTS)
        units = max(1, int(rnd.gauss(6 + m * 0.4, 3)))
        discount = rnd.choice([0, 0, 0.05, 0.1])
        rows.append((i, "2026-%02d" % m, region, name, units, price, discount))
    con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?)", rows)
    con.commit()
    return con
