from flask import Flask, render_template, request
import pickle
import os
import PyPDF2
from resume_parser import extract_skills

app = Flask(__name__)

# Folder to store uploaded resumes
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    # Get uploaded file
    file = request.files["resume_file"]

    if file.filename == "":
        return "No file selected"

    # Save file
    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(file_path)

    # Read PDF
    pdf_reader = PyPDF2.PdfReader(file_path)
    resume_text = ""

    for page in pdf_reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

    # Extract skills using NLP
    skills = extract_skills(resume_text)

    # IMPORTANT: Use skills for prediction
    skills_vector = vectorizer.transform([skills])

    # Predict job role
    job_role = model.predict(skills_vector)[0]

    # Confidence score
    score = round(
        model.predict_proba(skills_vector).max() * 100,
        2
    )

    return render_template(
        "result.html",
        skills=skills,
        job_role=job_role,
        score=score
    )

if __name__ == "__main__":
    app.run(debug=True)