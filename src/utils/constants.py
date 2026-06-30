"""
Application-wide constants.
"""

# -------------------------------------------------
# Source Priority (Higher number = Higher Priority)
# -------------------------------------------------

SOURCE_PRIORITY = {
    "csv": 1,
    "ats": 2,
    "notes": 3
}


# -------------------------------------------------
# Base Confidence Scores
# -------------------------------------------------

SOURCE_CONFIDENCE = {
    "csv": 0.90,
    "ats": 0.85,
    "notes": 0.60
}


# -------------------------------------------------
# Confidence Bonuses
# -------------------------------------------------

VALIDATION_BONUS = 0.05
MULTI_SOURCE_BONUS = 0.10
MAX_CONFIDENCE = 1.00


# -------------------------------------------------
# Skill Canonicalization Dictionary
# -------------------------------------------------

SKILL_MAP = {

    "python": "Python",
    "py": "Python",

    "javascript": "JavaScript",
    "js": "JavaScript",

    "typescript": "TypeScript",
    "ts": "TypeScript",

    "react": "React",
    "reactjs": "React",

    "node": "Node.js",
    "nodejs": "Node.js",

    "express": "Express.js",

    "html": "HTML",
    "css": "CSS",

    "sql": "SQL",

    "mysql": "MySQL",

    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",

    "mongodb": "MongoDB",
    "mongo": "MongoDB",

    "docker": "Docker",

    "kubernetes": "Kubernetes",
    "k8s": "Kubernetes",

    "git": "Git",

    "github": "GitHub",

    "aws": "AWS",
    "azure": "Azure",
    "gcp": "GCP",

    "ml": "Machine Learning",
    "machine learning": "Machine Learning",

    "dl": "Deep Learning",
    "deep learning": "Deep Learning",

    "java": "Java",

    "c++": "C++",
    "cpp": "C++",

    "golang": "Go",
    "go": "Go"
}


# -------------------------------------------------
# Supported Date Formats
# -------------------------------------------------

DATE_FORMATS = [

    "%Y-%m",

    "%b %Y",
    "%B %Y",

    "%m/%Y",

    "%Y/%m",

    "%Y-%m-%d",

    "%d-%m-%Y",

    "%d/%m/%Y"

]

COUNTRY_MAP = {
    "india": "IN",
    "united states": "US",
    "usa": "US",
    "united kingdom": "GB",
    "uk": "GB",
    "canada": "CA",
    "germany": "DE",
    "france": "FR",
    "australia": "AU",
    "singapore": "SG",
    "japan": "JP",
    "china": "CN"
}