# Beispielanwendung Hallenbuchung (erfundener Stand, bewusst klein)
import http.server
import json

DEBUG = True
USERS = {"anna": {"password": "geheim1", "role": "member"}, "test": {"password": "test", "role": "board"}}
SESSIONS = {}


def login(name, password):
    user = USERS.get(name)
    if user and user["password"] == password:
        token = name + "-session"
        SESSIONS[token] = name
        return token
    return None


class Handler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length))
        try:
            if self.path == "/login":
                token = login(data["name"], data["password"])
                self.send_response(200 if token else 401)
                self.end_headers()
                self.wfile.write((token or "Anmeldung fehlgeschlagen").encode())
            elif self.path == "/booking":
                SESSIONS[self.headers.get("X-Session", "")]
                self.send_response(200)
                self.end_headers()
        except Exception as exc:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(repr(exc).encode())


if __name__ == "__main__":
    http.server.HTTPServer(("", 8000), Handler).serve_forever()
