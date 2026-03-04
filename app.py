import os
from flask import Flask, request, render_template, send_file
from werkzeug.utils import secure_filename
import subprocess

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024 * 1024  # 1GB limit

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["video"]
    if file:
        filename = secure_filename(file.filename)
        input_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(input_path)

        output_path = os.path.join(OUTPUT_FOLDER, "processed_" + filename)

        subprocess.call(f"cp '{input_path}' '{output_path}'", shell=True)

        return send_file(output_path, as_attachment=True)

    return "No file uploaded"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
