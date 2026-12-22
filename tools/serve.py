"""Local preview of the online viewer.

    python tools/serve.py            # then open http://localhost:8000
    python tools/serve.py --rebuild  # after the bank archive changed (delete _site/bank first)

Serves site/ at "/", the unpacked bank at "/bank/" and the built index at "/data/". The first run
unpacks the add-on's "מאגר השאלות.7z" into _site/bank and builds _site/data.
"""
import functools
import http.server
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = {"/bank/": os.path.join(ROOT, "_site", "bank"), "/data/": os.path.join(ROOT, "_site", "data")}


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        clean = path.split("?", 1)[0].split("#", 1)[0]
        for prefix, base in MAP.items():
            if clean.startswith(prefix):
                rel = http.server.urllib.parse.unquote(clean[len(prefix):])
                full = os.path.normpath(os.path.join(base, rel))
                if os.path.commonpath([full, base]) != base:
                    return os.path.join(base, "__forbidden__")
                return full
        return super().translate_path(path)

    def guess_type(self, path):
        if path.endswith(".txt"):
            return "text/plain; charset=utf-8"
        return super().guess_type(path)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    port = int(args[0]) if args else 8000
    if "--rebuild" in sys.argv or not os.path.exists(os.path.join(MAP["/data/"], "index.json")):
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build_site.py"), "--out",
                        os.path.join(ROOT, "_site"), "--data-only"], check=True)
    handler = functools.partial(Handler, directory=os.path.join(ROOT, "site"))
    print(f"http://localhost:{port}", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()
