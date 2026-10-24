# THIS IS A TEST AND WILL NOT BE USED FOR PUBLIC ACCESS IN ITS CURRENT STATE

import http
import http.server
import signal
import sys


running = True

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory="public", **kwargs)


print("Server is running now")
server = http.server.ThreadingHTTPServer(("", 80), Handler)
#server.serve_forever()


def close_server(sig=None, frame=None): # Args are only here so this function can be passed to signal. They don't serve any purpose
    print("Server is closing now...")
    running = False
    sys.exit()

signal.signal(signal.SIGINT, close_server) # Gracefully close server upon ctrl+C or other forceful shutdown

while running:
    server.handle_request()