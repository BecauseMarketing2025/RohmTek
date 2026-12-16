"""Local preview server for the RohmTek prototype.

Serves the docs folder and accepts one kind of upload:
POST /save?name=<file>.glb writes the request body into docs/3d/.
Used by 3d/build.html to save the exported Tracer model.
"""
import http.server, os, re, sys, urllib.parse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
OUT = os.path.join(ROOT, '3d')
MAX = 20 * 1024 * 1024


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        name = urllib.parse.parse_qs(u.query).get('name', [''])[0]
        n = int(self.headers.get('Content-Length', '0'))
        if u.path != '/save' or not re.fullmatch(r'[A-Za-z0-9_.-]+\.glb', name) or not 0 < n <= MAX:
            self.send_error(400, 'bad request')
            return
        data = self.rfile.read(n)
        if data[:4] != b'glTF':
            self.send_error(400, 'not a GLB')
            return
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, name), 'wb') as f:
            f.write(data)
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()
        self.wfile.write(f'saved {name} ({n} bytes)'.encode())


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
    http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler).serve_forever()
