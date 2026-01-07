from flask import Flask, render_template, request
app = Flask(__name__, static_folder='templates', static_url_path='/static')

@app.route("/")
def index():
    decorations = {
        "candles": request.args.get("candles"),
        "chain": request.args.get("chain"),
        "balls": request.args.get("balls"),
    }
    return render_template("index.html", deco=decorations)

if __name__ == "__main__":
    app.run(debug=True)