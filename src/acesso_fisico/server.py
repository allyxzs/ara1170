import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import demo_items, evaluate
from .web import PAGE


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1170", "porta": 11700})
        elif self.path == "/api/demo":
            self._json(200, evaluate(demo_items()))
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/rotina":
            self._json(404, {"error": "not found"}); return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, evaluate(
                data["items"],
                work_minutes=data.get("work_minutes", 360),
                break_every_min=data.get("break_every_min", 45),
                break_minutes=data.get("break_minutes", 5)))
        except Exception as e:
            self._json(400, {"error": str(e)})

    def log_message(self, *a):
        pass


def serve():
    print("ARA 1170 Physical Accessibility Companion at http://127.0.0.1:11700")
    HTTPServer(("127.0.0.1", 11700), Handler).serve_forever()
