def match_jobs(skills):
    roles = []

    if "python" in [s.lower() for s in skills]:
        roles.append("Backend Developer")

    if "html" in [s.lower() for s in skills] or "css" in [s.lower() for s in skills]:
        roles.append("Frontend Developer")

    if "sql" in [s.lower() for s in skills]:
        roles.append("Database Engineer")

    if "machine learning" in [s.lower() for s in skills]:
        roles.append("Data Scientist")

    return roles