import os, sys, sqlite3, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from core import db, kpi


def tiny():
    con = sqlite3.connect(":memory:")
    con.executescript(db.SCHEMA)
    con.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?,?)", [
        (1, "2026-01", "North", "Starter", 2, 10.0, 0.0),
        (2, "2026-01", "South", "Plus", 1, 100.0, 0.6),
        (3, "2026-02", "North", "Team", 3, 10.0, 0.0)])
    return con


class T(unittest.TestCase):
    def test_headline(self):
        h = kpi.headline(tiny())
        self.assertEqual(h["orders"], 3)
        self.assertEqual(h["revenue"], 90.0)
        self.assertEqual(h["units"], 6)

    def test_monthly_growth(self):
        m = kpi.monthly(tiny())
        self.assertEqual([r["revenue"] for r in m], [60.0, 30.0])
        self.assertIsNone(m[0]["mom_growth_pct"])
        self.assertEqual(m[1]["mom_growth_pct"], -50.0)

    def test_breakdown_share(self):
        b = kpi.by_dimension(tiny(), "region")
        self.assertEqual(b[0]["name"], "North")
        self.assertAlmostEqual(sum(r["share_pct"] for r in b), 100.0, places=1)

    def test_bad_dimension_rejected(self):
        with self.assertRaises(ValueError):
            kpi.by_dimension(tiny(), "id; DROP TABLE orders")

    def test_discounts(self):
        d = kpi.discount_impact(tiny())
        self.assertEqual([r["discount"] for r in d], [0.0, 0.6])

    def test_seeded_db_size_and_determinism(self):
        a, b = db.build(), db.build()
        self.assertEqual(kpi.headline(a), kpi.headline(b))
        self.assertEqual(kpi.headline(a)["orders"], 600)


if __name__ == "__main__":
    unittest.main()
