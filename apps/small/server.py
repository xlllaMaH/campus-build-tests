import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = os.getenv("GREETING", "Hello from Campus Cloud").encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8000"))), Handler).serve_forever()
# run 1
# run 2
# run 3
# run 4
# run 5
# run 6
# run 7
# run 8
# run 9
# run 10
# run 11
# run 12
# run 13
# run 14
# run 15
# run 16
# run 17
# run 18
# run 19
# run 20
# run 21
# run 22
# run 23
# run 24
# run 25
# run 26
# run 27
# run 28
# run 29
# run 30
