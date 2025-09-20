from flask import Flask
import itertools

app = Flask(__name__)

# Messages that rotate forever
messages = itertools.cycle([
    "Hello 👋",
    "Welcome back!",
    "Here’s something new 🎉",
    "Dynamic DataMatrix demo",
    "Surprise data 🤖"
])

@app.route("/")
def home():
    return "<h1>Dynamic DataMatrix Demo</h1><p>Scan the code at /scan/123</p>"

@app.route("/scan/<code_id>")
def scan(code_id):
    # Normally you'd use a database to track code_id separately
    message = next(messages)
    return f"<h1>{message}</h1><p>Code ID: {code_id}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


git init
git add .
git commit -m "Dynamic DataMatrix demo"
git branch -M main
git remote add origin https://github.com/sako0429/dynamicdm.git
git push -u origin main
git config --global user.email "sako042919@gmail.com"   # (or whatever email you use for GitHub)
git config --global user.name "sako0429"
