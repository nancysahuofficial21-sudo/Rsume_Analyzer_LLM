from Response.onet_loader import get_skill_list

def extract_skills(job_description):

    skills_db = get_skill_list()

    jd = job_description.lower()

    matched_skills = []

    for skill in skills_db:

        if str(skill).lower() in jd:
            matched_skills.append(skill)

    return list(set(matched_skills))