"""
NLP Engine — spaCy based smart resume analyzer
"""
import spacy
import re

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# ─── Knowledge Base ───────────────────────────────────────────────

# Department / Background detection
DEPARTMENT_KEYWORDS = {
    "CSE": [
        "computer science", "cse", "information technology",
        "it", "software engineering", "computer engineering",
        "b.tech cse", "be cse", "btech it"
    ],
    "ECE": [
        "electronics", "ece", "electrical and communication",
        "embedded", "vlsi", "signal processing", "circuit"
    ],
    "MECH": [
        "mechanical", "mech", "automobile", "manufacturing",
        "thermal", "production", "cad", "cam", "solidworks"
    ],
    "CIVIL": [
        "civil", "structural", "construction",
        "autocad", "surveying", "environmental"
    ],
    "MBA": [
        "mba", "business administration", "management",
        "marketing", "finance", "hr", "human resources"
    ],
    "BCA_MCA": [
        "bca", "mca", "bachelor of computer application",
        "master of computer application"
    ]
}

# Role definitions with NLP context phrases
ROLE_PROFILES = {
    "Software Developer": {
        "skills": [
            "python", "java", "javascript", "c++", "c",
            "html", "css", "react", "nodejs", "flask",
            "django", "git", "sql", "mysql", "mongodb",
            "data structures", "algorithms", "oop", "api"
        ],
        "context_phrases": [
            "software development", "web development",
            "application development", "coding", "programming",
            "full stack", "backend", "frontend", "developer"
        ],
        "suitable_for": ["CSE", "BCA_MCA", "ECE"],
        "description": "Build software applications and systems"
    },
    "Data Analyst": {
        "skills": [
            "python", "sql", "excel", "pandas", "numpy",
            "tableau", "power bi", "statistics", "matplotlib",
            "data visualization", "data analysis", "r"
        ],
        "context_phrases": [
            "data analysis", "analytics", "business intelligence",
            "data driven", "insights", "visualization",
            "reporting", "dashboard", "data analyst"
        ],
        "suitable_for": ["CSE", "BCA_MCA", "ECE", "MBA"],
        "description": "Analyze data to find business insights"
    },
    "AI/ML Engineer": {
        "skills": [
            "python", "machine learning", "deep learning",
            "tensorflow", "pytorch", "scikit-learn", "nlp",
            "computer vision", "keras", "neural network",
            "pandas", "numpy", "statistics", "opencv"
        ],
        "context_phrases": [
            "machine learning", "artificial intelligence",
            "deep learning", "neural network", "model training",
            "nlp", "computer vision", "ai", "ml engineer"
        ],
        "suitable_for": ["CSE", "BCA_MCA", "ECE"],
        "description": "Build AI models and ML pipelines"
    },
    "Data Scientist": {
        "skills": [
            "python", "r", "statistics", "machine learning",
            "pandas", "numpy", "sql", "tableau",
            "hypothesis testing", "regression", "clustering"
        ],
        "context_phrases": [
            "data science", "statistical analysis",
            "predictive modeling", "research", "experimentation",
            "hypothesis", "data scientist"
        ],
        "suitable_for": ["CSE", "BCA_MCA", "ECE", "MBA"],
        "description": "Use statistics & ML to solve problems"
    },
    "DevOps Engineer": {
        "skills": [
            "docker", "kubernetes", "aws", "azure", "linux",
            "git", "jenkins", "ci/cd", "terraform", "ansible",
            "bash", "python", "cloud", "nginx"
        ],
        "context_phrases": [
            "devops", "cloud computing", "deployment",
            "infrastructure", "automation", "ci/cd pipeline",
            "containerization", "server management"
        ],
        "suitable_for": ["CSE", "BCA_MCA", "ECE"],
        "description": "Manage infrastructure and deployments"
    }
}

# Department to IT role mapping
DEPT_TO_ROLES = {
    "CSE": {
        "message": "Great background for IT roles!",
        "top_roles": [
            "Software Developer",
            "AI/ML Engineer",
            "Data Analyst"
        ]
    },
    "ECE": {
        "message": "ECE background is valuable in IT — "
                   "especially Embedded, IoT, and AI roles!",
        "top_roles": [
            "Software Developer",
            "Data Analyst",
            "DevOps Engineer"
        ]
    },
    "MECH": {
        "message": "Mech background with Python/Data skills "
                   "can transition into IT roles!",
        "top_roles": [
            "Data Analyst",
            "Software Developer"
        ]
    },
    "CIVIL": {
        "message": "Civil background can explore Data Analysis "
                   "and Project Management roles in IT!",
        "top_roles": [
            "Data Analyst"
        ]
    },
    "MBA": {
        "message": "MBA background fits well in Data Analytics, "
                   "Product Management, and Business Intelligence!",
        "top_roles": [
            "Data Analyst",
            "Data Scientist"
        ]
    },
    "BCA_MCA": {
        "message": "BCA/MCA background is perfect for IT roles!",
        "top_roles": [
            "Software Developer",
            "AI/ML Engineer",
            "Data Analyst"
        ]
    }
}


# ─── Core NLP Functions ───────────────────────────────────────────

def detect_department(text):
    """Detect student's academic department using NLP"""
    text_lower = text.lower()
    doc = nlp(text_lower[:1000])  # Check first 1000 chars

    for dept, keywords in DEPARTMENT_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                return dept
    return "CSE"  # Default


def extract_entities(text):
    """Use spaCy NER to extract organizations, dates etc."""
    doc = nlp(text[:3000])
    entities = {
        "organizations": [],
        "dates": [],
        "persons": []
    }
    for ent in doc.ents:
        if ent.label_ == "ORG":
            entities["organizations"].append(ent.text)
        elif ent.label_ == "DATE":
            entities["dates"].append(ent.text)
        elif ent.label_ == "PERSON":
            entities["persons"].append(ent.text)
    return entities


def smart_skill_extract(text):
    """NLP-based skill extraction with context"""
    text_lower = text.lower()
    doc = nlp(text_lower[:5000])

    found_skills = []
    all_skills = []
    for role_data in ROLE_PROFILES.values():
        all_skills.extend(role_data["skills"])
    all_skills = list(set(all_skills))

    # Token-based matching
    for skill in all_skills:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)

    # Context phrase matching using spaCy
    context_found = []
    for role, data in ROLE_PROFILES.items():
        for phrase in data["context_phrases"]:
            if phrase in text_lower:
                context_found.append({
                    "role": role,
                    "phrase": phrase
                })

    return list(set(found_skills)), context_found


def analyze_role_fit(text, department):
    """
    Core NLP function — analyze resume and score each role
    Returns ranked roles with scores and reasons
    """
    text_lower = text.lower()
    doc = nlp(text_lower[:5000])
    found_skills, context_matches = smart_skill_extract(text)

    role_analysis = {}

    for role, data in ROLE_PROFILES.items():
        # 1. Skill match score
        role_skills = data["skills"]
        matched_skills = [s for s in role_skills if s in found_skills]
        missing_skills = [s for s in role_skills if s not in found_skills]
        skill_score = round(
            (len(matched_skills) / len(role_skills)) * 100
        )

        # 2. Context phrase score
        context_score = 0
        matched_contexts = []
        for cm in context_matches:
            if cm["role"] == role:
                context_score += 15
                matched_contexts.append(cm["phrase"])
        context_score = min(context_score, 40)

        # 3. Department suitability score
        dept_score = 20 if department in data["suitable_for"] else 0

        # 4. Final weighted score
        final = round(
            (skill_score * 0.5) +
            (context_score * 0.3) +
            (dept_score * 0.2)
        )

        role_analysis[role] = {
            "score": final,
            "skill_score": skill_score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills[:5],
            "context_matches": matched_contexts,
            "description": data["description"],
            "suitable": department in data["suitable_for"]
        }

    # Sort by score
    ranked = sorted(
        role_analysis.items(),
        key=lambda x: x[1]["score"],
        reverse=True
    )

    return ranked, found_skills


def generate_smart_feedback(
    department, best_role, score, matched_skills, missing_skills
):
    """Generate personalized NLP-based feedback"""
    feedback = []

    # Department based message
    dept_info = DEPT_TO_ROLES.get(department, DEPT_TO_ROLES["CSE"])
    feedback.append(dept_info["message"])

    # Score based feedback
    if score >= 70:
        feedback.append(
            f"Strong match for {best_role}! "
            f"Your resume aligns well with this role."
        )
    elif score >= 40:
        feedback.append(
            f"Moderate match for {best_role}. "
            f"Adding {', '.join(missing_skills[:2])} "
            f"will significantly improve your profile."
        )
    else:
        feedback.append(
            f"You are in early stages for {best_role}. "
            f"Focus on learning "
            f"{', '.join(missing_skills[:3])} first."
        )

    # Skills feedback
    if matched_skills:
        feedback.append(
            f"Your strongest skills: "
            f"{', '.join(matched_skills[:4])}."
        )

    return feedback
def extract_sections_nlp(text):
    """Extract resume sections using strict NLP"""

    def get_section(start_kws, end_kws):
        lines = text.split('\n')
        section = []
        capture = False
        found_header = False

        for line in lines:
            ll = line.lower().strip()

            # Section header detect
            if any(k == ll or ll.startswith(k) for k in start_kws):
                capture = True
                found_header = True
                continue

            # Stop at next section
            if capture and any(
                k == ll or ll.startswith(k) for k in end_kws
            ):
                break

            # Collect lines
            if capture and line.strip():
                cleaned = line.strip().lstrip('•-→*|').strip()
                if cleaned and len(cleaned) > 3:
                    section.append(cleaned)

        # Only return if section header was actually found
        return section if found_header else []

    projects = get_section(
        ["projects", "project", "academic projects",
         "personal projects", "key projects"],
        ["education", "skills", "experience",
         "certification", "declaration",
         "internship", "achievement"]
    )

    certifications = get_section(
    [
        "certifications", "certification",
        "certificates", "courses", "achievements",
        "accomplishments", "additional",       
        "additional information", "extras"      
    ],
    ["education", "experience", "skills",
     "projects", "declaration", "internship"]
)
       

    # Strict internship detection
    internships = get_section(
        ["internships", "internship",
         "work experience", "industrial training",
         "experience"],
        ["education", "skills", "projects",
         "certification", "declaration", "achievement"]
    )

    education = get_section(
        ["education", "academic background",
         "educational qualification"],
        ["skills", "projects", "experience",
         "certification", "declaration", "internship"]
    )

    return {
        "projects": projects[:5],
        "certifications": certifications[:5],
        "internships": internships[:4],
        "education": education[:5]
    }
