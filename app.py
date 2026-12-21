from http.server import HTTPServer, BaseHTTPRequestHandler

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        message = b"""
        <html>
        <head><title>GitOps Demo</title></head>
        <body>
        <h1>GitOps version 2 successfully deployed!</h1>
        <p>Application deployed using GitOps and ArgoCD.</p>
        </body>
        </html>
        """
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(message)

HTTPServer(("0.0.0.0", 8080), App).serve_forever()
