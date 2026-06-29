import re

def create_sections(text):

    sections = {}

    patterns = {
        "education": r"Education(.*?)(?=Projects|$)",
        "projects": r"Projects(.*?)(?=Experience|$)",
        "experience": r"Experience(.*?)(?=Skills|$)",
        "skills": r"Skills(.*?)(?=Certificates|$)",
        "certificates": r"Certificates(.*)"
    }

    for section_name, pattern in patterns.items():

        match = re.search(
            pattern,
            text,
            re.DOTALL
        )

        if match:
            sections[section_name] = match.group(1).strip()

    return sections