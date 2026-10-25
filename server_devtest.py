# THIS IS A TEST SERVER AND WILL NOT BE USED FOR PUBLIC ACCESS

import http
import http.server
import signal
import sys

from site_handler import processRequest


running = True

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def do_GET(self):
        response = processRequest(self.command, self.path, self.headers)

        self.send_response(response["code"])

        for header in response["headers"]:
            self.send_header(header, response["headers"][header])
        self.end_headers()

        self.wfile.write(response["body"])

        print(response)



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