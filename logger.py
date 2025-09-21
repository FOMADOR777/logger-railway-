#!/usr/bin/env python3
from flask import Flask, request, redirect
import datetime

app = Flask(__name__)

# Final URL where the visitor will be redirected
REDIRECT_URL = "https://www.youtube.com/"

@app.route("/")
def index():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    ua = request.headers.get('User-Agent')
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("log.txt", "a") as f:
        f.write("[{}] IP: {} | User-Agent: {}\n".format(time, ip, ua))

    return redirect(REDIRECT_URL)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
