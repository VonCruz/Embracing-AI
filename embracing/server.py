"""Local-only demo server; no external APIs or dependencies."""
import argparse
import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from .engine import Profile, rank

ROOT = Path(__file__).resolve().parents[1]
PROFILES = [Profile(**p) for p in json.loads((ROOT / 'examples/profiles.json').read_text())]

class Handler(BaseHTTPRequestHandler):
    def respond(self, status, body, content_type):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(body)

    def json(self, status, data):
        self.respond(status, json.dumps(data).encode(), 'application/json; charset=utf-8')

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == '/':
            self.respond(200, (ROOT / 'embracing/index.html').read_bytes(), 'text/html; charset=utf-8')
        elif url.path == '/api/profiles':
            self.json(200, [p.__dict__ for p in PROFILES])
        elif url.path == '/api/matches':
            subject = next((p for p in PROFILES if p.id == parse_qs(url.query).get('id', [''])[0]), None)
            if subject is None:
                self.json(404, {'error': 'Unknown profile'})
            else:
                self.json(200, rank(subject, PROFILES))
        elif url.path == '/health':
            self.json(200, {'status': 'ok'})
        else:
            self.json(404, {'error': 'Not found'})

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1', args.port), Handler) as server:
        print(f'Open http://127.0.0.1:{args.port}', flush=True)
        server.serve_forever()
