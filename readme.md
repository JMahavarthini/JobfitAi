# JobFit AI

## About the Project

JobFit AI is a resume analysis tool developed to help students and job seekers understand how well their resume matches a target job role. Many candidates apply for internships and jobs without knowing whether they possess the required skills or whether their resume is ATS-friendly.

This project analyzes resumes, identifies matching and missing skills, calculates an ATS score, predicts suitable job roles, and provides recommendations to improve employability.

## Problem Statement

Many students are unsure whether their resume is suitable for a particular role before applying for internships and jobs. Existing ATS tools often provide only a score without clearly explaining what needs improvement.

JobFit AI addresses this problem by helping users understand their strengths, identify skill gaps, and improve their resumes before applying.

## Key Features

- Resume Upload and PDF Analysis
- ATS Score Calculation
- Role Fit Analysis
- Skill Match Detection
- Missing Skill Identification
- Resume Quality Evaluation
- Personalized Feedback
- Learning Recommendations
- Interview Question Suggestions

## Technologies Used

### Backend
- Python
- Flask

### NLP & Analysis
- spaCy
- Scikit-learn
- PDFPlumber

### Frontend
- HTML
- CSS
- JavaScript

## Skills Demonstrated

- Python Programming
- Flask Web Development
- Natural Language Processing (NLP)
- Resume Parsing
- PDF Data Extraction
- Skill Gap Analysis
- Problem Solving

## Project Structure

```text
ATS-Screening-Project/
├── modules/
│   ├── nlp_engine.py
│   └── quality_checker.py
├── templates/
│   ├── index.html
│   └── results.html
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm

venv\Scripts\activate
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Screenshots

### Home Page
Upload a resume and select a target role for analysis.

### Analysis Results
View ATS score, role fit analysis, matched skills, missing skills, recommendations, resume quality feedback, and interview preparation questions.

## Future Improvements

- LinkedIn Profile Analysis
- Job Recommendation System
- PDF Report Generation
- Career Roadmap Suggestions
- Additional Job Role Categories

## Author

Mahavarthini Jagatheesan

B.Tech Computer Science and Engineering  
SASTRA Deemed to be University