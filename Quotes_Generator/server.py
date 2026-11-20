from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import random
from urllib.parse import urlparse, parse_qs

QUOTES = {
    "Motivation": [
        {"quote": "Act as if what you do makes a difference. It does.", "author": "William James"},
        {"quote": "Dream big and dare to fail.", "author": "Norman Vaughan"}
    ],
    "Programming": [
        {"quote": "Talk is cheap. Show me the code.", "author": "Linus Torvalds"},
        {"quote": "Programs must be written for people to read.", "author": "Harold Abelson"}
    ],
    "Wisdom": [
        {"quote": "Knowing yourself is the beginning of all wisdom.", "author": "Aristotle"}
    ],
    "Life": [
        {"quote": "Life is really simple, but we insist on making it complicated.", "author": "Confucius"}
    ]
}

class PureHTMLQuoteHandler(SimpleHTTPRequestHandler):

    def render_page(self, quote_text, author):
        """Reads index.html and replaces placeholders with dynamic server values."""
        with open("index.html", "r", encoding="utf-8") as f:
            html_template = f.read()
        
        rendered_html = html_template.replace("{CURRENT_QUOTE}", quote_text)
        rendered_html = rendered_html.replace("{CURRENT_AUTHOR}", author)
        return rendered_html

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/":
            query_params = parse_qs(parsed.query)
            category = query_params.get("category", ["Motivation"])[0]

            quotes_list = QUOTES.get(category, QUOTES["Motivation"])
            selected = random.choice(quotes_list)

            full_html = self.render_page(selected["quote"], selected["author"])

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(full_html.encode("utf-8"))
        else:
            super().do_GET()

    def do_POST(self):
        if self.path == "/add":
            content_length = int(self.headers['Content-Length'])
            raw_body = self.rfile.read(content_length).decode('utf-8')

            form_data = parse_qs(raw_body)
            
            new_quote = form_data.get("quote", [""])[0]
            new_author = form_data.get("author", [""])[0]
            category = form_data.get("category", ["Motivation"])[0]

            if new_quote and new_author:
                if category not in QUOTES:
                    QUOTES[category] = []
                QUOTES[category].append({"quote": new_quote, "author": new_author})

            self.send_response(303)
            self.send_header("Location", f"/?category={category}")
            self.end_headers()

def run_server():
    server_address = ("", 8000)
    httpd = HTTPServer(server_address, PureHTMLQuoteHandler)
    print("🚀 Server running without JavaScript on http://localhost:8000 ...")
    httpd.serve_forever()

if __name__ == "__main__":
    run_server()