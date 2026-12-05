REV = "SUM(units * unit_price * (1 - discount))"


def _rows(con, sql, args=()):
    cur = con.execute(sql, args)
    cols = [c[0] for c in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


def headline(con):
    r = _rows(con, "SELECT COUNT(*) AS orders, ROUND(%s,2) AS revenue, SUM(units) AS units, "
                   "ROUND(%s/COUNT(*),2) AS avg_order_value FROM orders" % (REV, REV))[0]
    return r


def monthly(con):
    rows = _rows(con, "SELECT month, ROUND(%s,2) AS revenue FROM orders GROUP BY month ORDER BY month" % REV)
    prev = None
    for r in rows:
        r["mom_growth_pct"] = None if not prev else round((r["revenue"] - prev) / prev * 100, 1)
        prev = r["revenue"]
    return rows


def by_dimension(con, dim):
    if dim not in ("region", "product"):
        raise ValueError("dim must be region or product")
    rows = _rows(con, "SELECT %s AS name, COUNT(*) AS orders, ROUND(%s,2) AS revenue FROM orders "
                      "GROUP BY %s ORDER BY revenue DESC" % (dim, REV, dim))
    total = sum(r["revenue"] for r in rows) or 1
    for r in rows:
        r["share_pct"] = round(r["revenue"] / total * 100, 1)
    return rows


def discount_impact(con):
    return _rows(con, "SELECT discount, COUNT(*) AS orders, ROUND(AVG(units),2) AS avg_units, "
                      "ROUND(%s,2) AS revenue FROM orders GROUP BY discount ORDER BY discount" % REV)
