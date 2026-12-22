from flask import Flask, send_from_directory, request, redirect, url_for
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
ASSETS_DIR = os.path.join(FRONTEND_DIR, "assets")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")

@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/about")
def about():
    return send_from_directory(FRONTEND_DIR, "about.html")

@app.route("/video")
def video():
    return send_from_directory(FRONTEND_DIR, "video.html")

@app.route("/portfolio")
def portfolio():
    return send_from_directory(FRONTEND_DIR, "portfolio.html")

@app.route("/assets/<path:filename>")
def serve_assets(filename):
    return send_from_directory(ASSETS_DIR, filename)

@app.route("/<path:filename>")
def serve_frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()
    # Replace this with database storage or email sending as needed
    print(f"Inquiry received from {name} ({email}): {message}")
    return redirect(url_for("home") + "?submitted=1#contact")

if __name__ == "__main__":
    logo_path = os.path.join(ASSETS_DIR, "logo.png")
    print("FRONTEND_DIR:", FRONTEND_DIR)
    print("Logo found?:", os.path.exists(logo_path))
    app.run(debug=True, port=5001, threaded=True)