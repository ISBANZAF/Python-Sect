from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import random
from urllib.parse import urlparse, parse_qs

QUOTES = {
    "Motivation": [
        {"quotes": "Dream big and dare to fail.", "author": "Norman Vaughan"},
        {"quotes": "Everything you've ever wanted is on the other side of fear.", "author": "George Addair"},
        {"quotes": "Act as if what you do makes a difference. It does.", "author": "William James"},
        {"quotes": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"},
        {"quotes": "Start where you are. Use what you have. Do what you can.", "author": "Arthur Ashe"},
    ],

    "Life": [
        {"quotes": "The unexamined life is not worth living.", "author": "Socrates"},
        {"quotes": "Life is really simple, but we insist on making it complicated.", "author": "Confucius"},
        {"quotes": "In the middle of difficulty lies opportunity.", "author": "Albert Einstein"},
        {"quotes": "Life is what happens when you're busy making other plans.", "author": "John Lennon"},
        {"quotes": "To live is the rarest thing in the world. Most people exist, that is all.", "author": "Oscar Wilde"},
    ],

    "Success": [
        {"quotes": "Success is not final, failure is not fatal: it is the courage to continue that counts.", "author": "Winston Churchill"},
        {"quotes": "The secret of getting ahead is getting started.", "author": "Mark Twain"},
        {"quotes": "Don't watch the clock; do what it does. Keep going.", "author": "Sam Levenson"},
        {"quotes": "Opportunities don't happen. You create them.", "author": "Chris Grosser"},
        {"quotes": "Success usually comes to those who are too busy to be looking for it.", "author": "Henry David Thoreau"},
    ],

    "Learning": [
        {"quotes": "Live as if you were to die tomorrow. Learn as if you were to live forever.", "author": "Mahatma Gandhi"},
        {"quotes": "The beautiful thing about learning is that no one can take it away from you.", "author": "B. B. King"},
        {"quotes": "Tell me and I forget. Teach me and I remember. Involve me and I learn.", "author": "Benjamin Franklin"},
        {"quotes": "Education is the most powerful weapon which you can use to change the world.", "author": "Nelson Mandela"},
        {"quotes": "The more that you read, the more things you will know.", "author": "Dr. Seuss"},
    ],

    "Wisdom": [
        {"quotes": "Knowing yourself is the beginning of all wisdom.", "author": "Aristotle"},
        {"quotes": "The only true wisdom is in knowing you know nothing.", "author": "Socrates"},
        {"quotes": "What we think, we become.", "author": "Buddha"},
        {"quotes": "He who has a why to live can bear almost any how.", "author": "Friedrich Nietzsche"},
        {"quotes": "Knowing others is intelligence; knowing yourself is true wisdom.", "author": "Lao Tzu"},
    ],

    "Perseverance": [
        {"quotes": "Fall seven times, stand up eight.", "author": "Japanese Proverb"},
        {"quotes": "It always seems impossible until it's done.", "author": "Nelson Mandela"},
        {"quotes": "Our greatest glory is not in never falling, but in rising every time we fall.", "author": "Confucius"},
        {"quotes": "Hardships often prepare ordinary people for an extraordinary destiny.", "author": "C. S. Lewis"},
        {"quotes": "Great works are performed not by strength but by perseverance.", "author": "Samuel Johnson"},
    ],

    "Leadership": [
        {"quotes": "Example is not the main thing in influencing others. It is the only thing.", "author": "Albert Schweitzer"},
        {"quotes": "A leader is one who knows the way, goes the way, and shows the way.", "author": "John C. Maxwell"},
        {"quotes": "Leadership and learning are indispensable to each other.", "author": "John F. Kennedy"},
        {"quotes": "Do not follow where the path may lead. Go instead where there is no path and leave a trail.", "author": "Ralph Waldo Emerson"},
        {"quotes": "The greatest leader is not necessarily the one who does the greatest things.", "author": "Ronald Reagan"},
    ],

    "Creativity": [
        {"quotes": "Creativity is intelligence having fun.", "author": "Albert Einstein"},
        {"quotes": "You can't use up creativity. The more you use, the more you have.", "author": "Maya Angelou"},
        {"quotes": "Every artist was first an amateur.", "author": "Ralph Waldo Emerson"},
        {"quotes": "The chief enemy of creativity is good sense.", "author": "Pablo Picasso"},
        {"quotes": "Imagination is more important than knowledge.", "author": "Albert Einstein"},
    ],

    "Stoicism": [
        {"quotes": "Waste no more time arguing what a good man should be. Be one.", "author": "Marcus Aurelius"},
        {"quotes": "We suffer more often in imagination than in reality.", "author": "Seneca"},
        {"quotes": "It's not what happens to you, but how you react to it that matters.", "author": "Epictetus"},
        {"quotes": "The happiness of your life depends upon the quality of your thoughts.", "author": "Marcus Aurelius"},
        {"quotes": "No man is free who is not master of himself.", "author": "Epictetus"},
    ],

    "Programming": [
        {"quotes": "Programs must be written for people to read.", "author": "Harold Abelson"},
        {"quotes": "Talk is cheap. Show me the code.", "author": "Linus Torvalds"},
        {"quotes": "Simplicity is the soul of efficiency.", "author": "Austin Freeman"},
        {"quotes": "Code is like humor. When you have to explain it, it's bad.", "author": "Cory House"},
        {"quotes": "First, solve the problem. Then, write the code.", "author": "John Johnson"},
    ],
}

class QuoteAPIHandler(SimpleHTTPRequestHandler):

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/quote":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*") 
            self.end_headers()

            consist = parse_qs(parsed.query)

            category = consist.get("Category", [None])[0]

            quotes = QUOTES[category]

            selected_quote = random.choice(quotes)

            json_bytes = json.dumps(selected_quote).encode("utf-8")
            self.wfile.write(json_bytes)

        else:
            super().do_GET()

def run_server():
    server_address = ("", 8000)
    httpd = HTTPServer(server_address, QuoteAPIHandler)
    print("🚀 Server running on http://localhost:8000 ...")
    httpd.serve_forever()

if __name__ == "__main__":
    run_server()