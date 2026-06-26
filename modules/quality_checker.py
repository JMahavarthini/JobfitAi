"""
Resume Quality Checker Module
"""
import re


def check_resume_quality(text):
    """Comprehensive resume quality analysis"""
    issues = []
    suggestions = []
    text_lower = text.lower()

    # 1. Length check
    words = len(text.split())
    if words < 100:
        issues.append("Resume too short")
        suggestions.append(
            "Add more details — projects, skills, education"
        )
    elif words > 1200:
        issues.append("Resume too long")
        suggestions.append("Keep to 1 page for freshers")

    # 2. Section checks
    sections = {
        "Education": [
            "education", "qualification", "degree",
            "b.tech", "btech", "b.e", "be", "bsc"
        ],
        "Skills": [
            "skills", "technical skills",
            "technologies", "tools", "competencies"
        ],
        "Projects": ["project", "projects"],
        "Contact": [
            "email", "phone", "mobile",
            "contact", "linkedin", "github"
        ]
    }
    for section, keywords in sections.items():
        if not any(k in text_lower for k in keywords):
            issues.append(f"Missing {section} section")
            suggestions.append(f"Add a {section} section")

    # 3. Email check
    if not re.search(r'[\w.\-]+@[\w.\-]+\.\w+', text):
        issues.append("Email address not found")
        suggestions.append("Add your email address")

    # 4. Phone check
    phone_patterns = [
        r'\+91[\s\-]?\d{10}',
        r'\+91[\s\-]?\d{5}[\s\-]\d{5}',
        r'\b\d{10}\b',
        r'\b\d{5}[\s\-]\d{5}\b'
    ]
    if not any(re.search(p, text) for p in phone_patterns):
        issues.append("Phone number not found")
        suggestions.append("Add phone number (+91XXXXXXXXXX)")

    # 5. GitHub check
    if "github" not in text_lower:
        issues.append("GitHub profile not found")
        suggestions.append(
            "Add GitHub link — very important for IT roles!"
        )

    # 6. LinkedIn check
    if "linkedin" not in text_lower:
        issues.append("LinkedIn profile not found")
        suggestions.append("Add your LinkedIn profile link")

    # 7. Action verbs check
    action_verbs = [
        "developed", "built", "created", "implemented",
        "designed", "achieved", "managed", "led",
        "improved", "deployed", "automated"
    ]
    has_action = any(v in text_lower for v in action_verbs)
    if not has_action:
        issues.append("No action verbs found")
        suggestions.append(
            "Use action verbs: Developed, Built, "
            "Implemented, Designed..."
        )

    quality_score = max(0, 100 - (len(issues) * 10))
    return issues, suggestions, quality_score