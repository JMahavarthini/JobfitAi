from flask import (
    Flask, render_template, request,
    make_response, redirect, url_for, session
)
import pdfplumber
import os

from modules.nlp_engine import (
    detect_department,
    analyze_role_fit,
    generate_smart_feedback,
    extract_sections_nlp
)
from modules.quality_checker import check_resume_quality

app = Flask(__name__)
app.secret_key = "jobfit2024secret"
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

RECOMMENDATIONS = {
    "python": {"learn": "Python Programming","resource": "CS50P Harvard (Free)","project": "CLI automation script"},
    "sql": {"learn": "SQL for Beginners","resource": "SQLZoo (Free)","project": "Student Database System"},
    "machine learning": {"learn": "ML Fundamentals","resource": "Andrew Ng – Coursera","project": "House Price Prediction"},
    "docker": {"learn": "Docker Basics","resource": "freeCodeCamp YouTube","project": "Dockerize Flask App"},
    "tableau": {"learn": "Tableau Public","resource": "Tableau Free Training","project": "COVID Dashboard"},
    "git": {"learn": "Git & GitHub","resource": "freeCodeCamp Git Tutorial","project": "Push projects to GitHub"},
    "tensorflow": {"learn": "TensorFlow 2.0","resource": "TF Official Tutorials","project": "Image Classifier CNN"},
    "react": {"learn": "React JS","resource": "Scrimba React Course","project": "Portfolio Website"},
    "statistics": {"learn": "Statistics for DS","resource": "Khan Academy (Free)","project": "Hypothesis Testing"},
    "pandas": {"learn": "Pandas Library","resource": "Kaggle Pandas Course","project": "EDA on Kaggle Dataset"},
    "numpy": {"learn": "NumPy Basics","resource": "NumPy Official Docs","project": "Matrix operations"},
    "javascript": {"learn": "JavaScript","resource": "javascript.info (Free)","project": "Interactive portfolio"},
    "java": {"learn": "Core Java","resource": "Java MOOC Helsinki","project": "Student Management System"},
    "flask": {"learn": "Flask Framework","resource": "Flask Official Docs","project": "Build a REST API"},
    "deep learning": {"learn": "Deep Learning","resource": "Fast.ai Course (Free)","project": "Image Classification"},
    "c++": {"learn": "C++ Programming","resource": "learncpp.com (Free)","project": "Data Structures"},
    "nlp": {"learn": "NLP","resource": "Hugging Face Course (Free)","project": "Resume keyword extractor"},
    "scikit-learn": {"learn": "Scikit-learn","resource": "Scikit-learn Docs","project": "Churn Prediction"},
    "aws": {"learn": "AWS Cloud","resource": "AWS Free Tier","project": "Deploy app on EC2"},
    "r": {"learn": "R Programming","resource": "R for Data Science","project": "Statistical analysis"}
}

INTERVIEW_QUESTIONS = {
    "python": ["What is list comprehension?","Difference between list and tuple?","What are decorators?"],
    "sql": ["Difference between WHERE and HAVING?","Types of JOINs?","What is indexing?"],
    "machine learning": ["Supervised vs Unsupervised?","What is overfitting?","Explain bias-variance tradeoff."],
    "deep learning": ["What is backpropagation?","CNN vs RNN?","What is dropout?"],
    "flask": ["Flask vs Django?","Explain Flask routing.","How to handle file uploads?"],
    "git": ["git merge vs rebase?","What is a pull request?","How to resolve conflicts?"],
    "docker": ["What is Docker?","Image vs Container?","What is Docker Compose?"],
    "java": ["4 pillars of OOP?","Abstract class vs Interface?","What is JVM?"],
    "javascript": ["let vs var vs const?","What is event bubbling?","Explain async/await."],
    "pandas": ["What is a DataFrame?","loc vs iloc?","Handle missing values?"],
    "tensorflow": ["What is a tensor?","Keras vs TensorFlow?","What is eager execution?"]
}


def extract_text_from_pdf(filepath):
    text = ""
    try:
        with pdfplumber.open(filepath) as pdf:
            for page in pdf.pages:
                t = page.extract_text()
                if t:
                    text += t + "\n"
    except Exception:
        pass
    return text


def get_recommendations(missing_skills):
    recs = []
    for skill in missing_skills[:5]:
        if skill.lower() in RECOMMENDATIONS:
            recs.append({
                "skill": skill,
                "data": RECOMMENDATIONS[skill.lower()]
            })
    return recs


def get_interview_questions(matched_skills):
    qs = []
    for skill in matched_skills[:5]:
        if skill.lower() in INTERVIEW_QUESTIONS:
            qs.append({
                "skill": skill,
                "questions": INTERVIEW_QUESTIONS[skill.lower()]
            })
    return qs


@app.route("/")
def home():
    """Home — upload form only"""
    response = make_response(
        render_template("index.html")
    )
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/upload", methods=["POST"])
def upload_resume():
    """Analyze resume → store in session → redirect to results"""
    if "resume" not in request.files:
        return render_template(
            "index.html", error="No file uploaded"
        )

    file = request.files["resume"]
    if file.filename == "":
        return render_template(
            "index.html", error="No file selected"
        )

    selected_role = request.form.get("role", "").strip()

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"], file.filename
    )
    file.save(filepath)
    resume_text = extract_text_from_pdf(filepath)
    os.remove(filepath)

    if not resume_text.strip():
        return render_template(
            "index.html",
            error="Could not read PDF. Try another file."
        )

    # NLP Analysis
    department = detect_department(resume_text)
    ranked_roles, found_skills = analyze_role_fit(
        resume_text, department
    )

    # Role selection
    if selected_role:
        best_role = selected_role
        best_data = next(
            (data for role, data in ranked_roles
             if role == selected_role),
            ranked_roles[0][1]
        )
    else:
        best_role = ranked_roles[0][0]
        best_data = ranked_roles[0][1]

    feedback = generate_smart_feedback(
        department, best_role,
        best_data["score"],
        best_data["matched_skills"],
        best_data["missing_skills"]
    )

    sections = extract_sections_nlp(resume_text)
    issues, suggestions, quality_score = check_resume_quality(
        resume_text
    )
    recommendations = get_recommendations(best_data["missing_skills"])
    interview_qs = get_interview_questions(best_data["matched_skills"])

    # Store in session
    session["result"] = {
        "department": department,
        "best_role": best_role,
        "best_score": best_data["score"],
        "best_description": best_data["description"],
        "ranked_roles": ranked_roles,
        "found_skills": found_skills,
        "matched_skills": best_data["matched_skills"],
        "missing_skills": best_data["missing_skills"],
        "feedback": feedback,
        "projects": sections["projects"],
        "certifications": sections["certifications"],
        "internships": sections["internships"],
        "education": sections["education"],
        "quality_score": quality_score,
        "issues": issues,
        "suggestions": suggestions,
        "recommendations": recommendations,
        "interview_qs": interview_qs,
        "selected_role": selected_role
    }

    return redirect(url_for("results"))


@app.route("/results")
def results():
    """Results page"""
    result = session.get("result", None)
    if not result:
        return redirect(url_for("home"))
    response = make_response(
        render_template("results.html", result=result)
    )
    response.headers["Cache-Control"] = "no-store"
    return response


if __name__ == "__main__":
    app.run()