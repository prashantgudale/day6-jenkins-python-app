from http.server import HTTPServer, BaseHTTPRequestHandler

def welcome():
    return "Hello from prashant gudale!"

class AppHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path in ["/", "/health"]:
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(welcome().encode())
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5000), AppHandler)
    print("Application running on port 5000")
    server.serve_forever()
