from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return """
    <h1>🐳 나의 첫 번째 웹 컨테이너!</h1>
    <p>Flask + Docker 조합이야.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)