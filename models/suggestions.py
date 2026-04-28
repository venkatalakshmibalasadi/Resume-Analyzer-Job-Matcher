def get_suggestions(text, skills):
    suggestions = []

    if len(skills) < 3:
        suggestions.append("Add more technical skills")

    if "project" not in text:
        suggestions.append("Include a projects section")

    if "experience" not in text:
        suggestions.append("Add work experience")

    return suggestions