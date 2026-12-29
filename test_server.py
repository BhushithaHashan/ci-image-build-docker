import threading, urllib.request
from http.server import HTTPServer
from server import Handler

srv = HTTPServer(("127.0.0.1", 0), Handler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()

body = urllib.request.urlopen(f"http://127.0.0.1:{port}").read().decode()
assert body == "STATUS: HEALTHY", f"Unexpected body: {body}"
print("HTTP HEALTH TEST PASSED")
