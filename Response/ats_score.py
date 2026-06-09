from Response.skill_extractor import extract_skills

def calculate_ats_score(resume_text, job_description):

    jd_skills = extract_skills(job_description)

    resume_text = resume_text.lower()

    matched_skills = []

    for skill in jd_skills:

        if skill.lower() in resume_text:
            matched_skills.append(skill)

    missing_skills = []

    for skill in jd_skills:

        if skill not in matched_skills:
            missing_skills.append(skill)

    score = (
        len(matched_skills)
        / len(jd_skills)
        * 100
        if len(jd_skills) > 0
        else 0
    )
    print("JD Skills:", jd_skills)
    print("Matched Skills:", matched_skills)
    print("Missing Skills:", missing_skills)
    print("Score:", score)
    return (
        round(score, 2),
        matched_skills,
        missing_skills
    )