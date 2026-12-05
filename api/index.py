import json, os, sys
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from core import db, kpi  # noqa: E402

CON = db.build()


def route(ep, qs):
    if ep == "headline":
        return 200, kpi.headline(CON)
    if ep == "monthly":
        return 200, kpi.monthly(CON)
    if ep == "breakdown":
        dim = qs.get("by", ["region"])[0]
        try:
            return 200, kpi.by_dimension(CON, dim)
        except ValueError as e:
            return 400, {"error": str(e)}
    if ep == "discounts":
        return 200, kpi.discount_impact(CON)
    return 200, {"endpoints": ["/api/headline", "/api/monthly", "/api/breakdown?by=region|product", "/api/discounts"]}


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        qs = parse_qs(u.query)
        ep = qs.get("ep", [u.path.rsplit("/", 1)[-1]])[0]
        code, body = route(ep, qs)
        out = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)
