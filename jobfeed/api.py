"""Small standard-library HTTP API for searching the job feed."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from .feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            self.send_error(404, "Not found")
            return

        params = parse_qs(request.query)
        city = params.get("city", [None])[0]
        role_contains = params.get("q", [None])[0]
        fresher_only = params.get("fresher_only", ["true"])[0].casefold() not in {
            "false", "0", "no"
        }

        jobs = search(load(DATA_PATH), city=city, role_contains=role_contains,
                      fresher_only=fresher_only)
        body = json.dumps(jobs).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    server = HTTPServer(("127.0.0.1", 8000), JobsHandler)
    print("Serving job search at http://127.0.0.1:8000/jobs")
    server.serve_forever()


if __name__ == "__main__":
    main()
