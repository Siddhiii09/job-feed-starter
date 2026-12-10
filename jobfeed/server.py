"""HTTP API for searching the job feed."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search


def make_handler(jobs):
    class JobHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            request = urlsplit(self.path)
            if request.path != "/jobs":
                self.send_error(404, "Not Found")
                return

            params = parse_qs(request.query)
            results = search(
                jobs,
                city=params.get("city", [None])[0],
                role_contains=params.get("q", [None])[0],
            )
            body = json.dumps(results).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return JobHandler


def main():
    parser = argparse.ArgumentParser(description="Serve the fresher job feed.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    data_path = Path(__file__).resolve().parent.parent / "data" / "jobs.json"
    jobs = load(data_path)
    with ThreadingHTTPServer((args.host, args.port), make_handler(jobs)) as server:
        print("Serving job feed at http://{}:{}/jobs".format(args.host, args.port))
        server.serve_forever()


if __name__ == "__main__":
    main()
