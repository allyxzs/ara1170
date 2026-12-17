import json, os, re, sys, threading, unittest, urllib.request
from http.server import HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from acesso_fisico.core import break_plan, chart_svg, demo_items, evaluate
from acesso_fisico.server import Handler
from acesso_fisico.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def i18n_keys():
    starts = {lang: PAGE.index(f"\n{lang}:{{") for lang in ("en", "pt", "es")}
    end = PAGE.index("}};", starts["es"])
    segs = {"en": PAGE[starts["en"]:starts["pt"]],
            "pt": PAGE[starts["pt"]:starts["es"]],
            "es": PAGE[starts["es"]:end]}
    return {lang: set(re.findall(r'(?<![A-Za-z_])([a-z][a-z_]*):"', seg))
            for lang, seg in segs.items()}


class TestAcesso(unittest.TestCase):
    def test_demo_score(self):
        s = evaluate(demo_items())
        self.assertEqual(s["score"], 59.6)
        self.assertEqual(s["grade"], "attention")
        self.assertEqual((s["ok_count"], s["count"], s["pending_count"]), (6, 13, 7))
        self.assertEqual(s["by_category"]["mobility"]["score"], 83.3)
        self.assertEqual(s["break_count"], 7)

    def test_priorities_ranked(self):
        s = evaluate(demo_items())
        self.assertEqual(s["priorities"][0]["name"], "Grab bars checked")
        self.assertEqual([p["status"] for p in s["priorities"][:3]],
                         ["missing", "missing", "missing"])
        self.assertTrue(all(p["action"] for p in s["priorities"]))

    def test_na_excluded_and_perfect(self):
        items = [{"name": "A", "category": "reach", "status": "ok", "weight": 2},
                 {"name": "B", "category": "reach", "status": "na", "weight": 3}]
        s = evaluate(items)
        self.assertEqual(s["score"], 100.0)
        self.assertEqual(s["grade"], "strong")

    def test_break_plan(self):
        plan = break_plan(360, 45, 5)
        self.assertEqual([b["at"] for b in plan],
                         ["09:45", "10:30", "11:15", "12:00", "12:45", "13:30", "14:15"])
        with self.assertRaises(ValueError):
            break_plan(360, 0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            evaluate([])
        with self.assertRaises(ValueError):
            evaluate([{"name": "X", "category": "space", "status": "ok"}])
        with self.assertRaises(ValueError):
            evaluate([{"name": "X", "category": "reach", "status": "maybe"}])
        with self.assertRaises(ValueError):
            evaluate([{"name": "X", "category": "reach", "status": "ok", "weight": 9}])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_items()), chart_svg(demo_items()))
        self.assertIn("mobility", chart_svg(demo_items()))
        self.assertIn("59.6", chart_svg(demo_items()))

    def test_trilingual_page(self):
        for needle in ["localStorage", "ara1170-lang", 'data-lang="en"',
                       'data-lang="pt"', 'data-lang="es"', "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        keys = i18n_keys()
        self.assertEqual(keys["en"], keys["pt"])
        self.assertEqual(keys["en"], keys["es"])
        self.assertGreater(len(keys["en"]), 40)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/rotina.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(evaluate(data["items"])["score"], 59.6)

    def test_api(self):
        srv = HTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever, daemon=True)
        th.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1170", "porta": 11700})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["score"], 59.6)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/rotina",
                data=json.dumps({"items": demo_items()}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["pending_count"], 7)
        finally:
            srv.shutdown(); srv.server_close()


if __name__ == "__main__":
    unittest.main()
