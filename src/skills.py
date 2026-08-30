import re
import spacy

# Load spaCy English small model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# Comprehensive skill dictionary for matching
SKILL_DATABASE = [
    "python", "java", "c++", "c#", "r", "sql", "nosql", "postgres", "mongodb",
    "scikit-learn", "tensorflow", "pytorch", "keras", "spacy", "nltk", "pandas",
    "numpy", "matplotlib", "seaborn", "xgboost", "lightgbm", "docker", "kubernetes",
    "aws", "azure", "gcp", "git", "github", "linux", "rest api", "fastapi", "flask",
    "django", "power bi", "tableau", "excel", "data analysis", "machine learning",
    "deep learning", "nlp", "computer vision", "statistics", "feature engineering",
    "communication", "teamwork", "leadership", "problem solving"
]

def extract_skills(text: str) -> set:
    """Extracts skills from text using phrase matching against the skill dictionary."""
    text_lower = text.lower()
    found_skills = set()
    
    for skill in SKILL_DATABASE:
        # Use regex boundary matching to prevent partial word matches
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)
            
    return found_skills