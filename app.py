from http.server import HTTPServer, BaseHTTPRequestHandler

REG_NO = "INFT231101034"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        message = f"CI/CD Pipeline Live Verified by {REG_NO}\n"
        self.wfile.write(message.encode("utf-8"))

if __name__ == "__main__":
    print("Starting server on port 8080...")
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
