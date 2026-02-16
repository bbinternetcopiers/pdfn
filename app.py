from flask import Flask, render_template, request, send_file
import pikepdf, os, uuid

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.after_request
def allow_iframe(response):
    response.headers["X-Frame-Options"] = "ALLOWALL"
    return response

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/compress", methods=["POST"])
def compress():
    if "pdf" not in request.files:
        return "No file uploaded", 400

    file = request.files["pdf"]

    filename = str(uuid.uuid4()) + ".pdf"
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    output_path = os.path.join(UPLOAD_FOLDER, "compressed_" + filename)

    file.save(input_path)

    pdf = pikepdf.open(input_path)
    pdf.save(output_path, optimize_streams=True)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run()