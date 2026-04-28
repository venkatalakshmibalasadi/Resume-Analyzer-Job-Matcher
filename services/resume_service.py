from utils.parser import extract_text
from models.skill_extractor import extract_skills
from models.job_matcher import match_jobs
from models.suggestions import get_suggestions

def process_resume(file):
    text = extract_text(file)

    skills = extract_skills(text)
    jobs = match_jobs(skills)
    suggestions = get_suggestions(text, skills)

    return {
        "skills": skills,
        "recommended_jobs": jobs,
        "suggestions": suggestions
    }