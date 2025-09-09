import http.server
import socketserver
import os

# Set the directory to serve files from
WEB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thursday.social')
os.chdir(WEB_DIR)

# Set port for the server
PORT = 8000

# Create handler for serving files
Handler = http.server.SimpleHTTPRequestHandler

# Create server
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving at http://localhost:{PORT}")
    print(f"Serving files from: {WEB_DIR}")
    # Start server
    httpd.serve_forever()