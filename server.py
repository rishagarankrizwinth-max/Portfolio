"""Local preview server for the RizKa portfolio.
Put this file next to index.html, then run:  python server.py
To open it from a phone on the same Wi-Fi:    python server.py --phone
"""
import functools, http.server, os, socket, sys, webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))
PHONE = "--phone" in sys.argv

class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".glb": "model/gltf-binary", ".js": "text/javascript"}
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")  # always show your latest edits
        super().end_headers()

def start():
    host = "0.0.0.0" if PHONE else "127.0.0.1"
    handler = functools.partial(Handler, directory=ROOT)
    for port in range(8000, 8020):  # try the next port if one is busy
        try:
            return http.server.ThreadingHTTPServer((host, port), handler), port
        except OSError:
            pass
    sys.exit("No free port between 8000 and 8019.")

server, port = start()
url = f"http://localhost:{port}/"
print(f"RizKa portfolio: {url}")
if PHONE:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        print(f"On your phone:   http://{s.getsockname()[0]}:{port}/")
    except OSError:
        print("Could not find your network address. Check your Wi-Fi.")
    finally:
        s.close()
print("Press Ctrl+C to stop.")
webbrowser.open(url)
try:
    server.serve_forever()
except KeyboardInterrupt:
    server.server_close()
