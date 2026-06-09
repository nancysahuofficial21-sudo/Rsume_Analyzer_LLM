def input_prompt(text_content, job_description, ats_score, matched_skills, missing_skills):
    prompt = f"""

    You are an expert ATS Resume Reviewer.

    Analyze the resume against the job description and provide output in EXACTLY the following format.

    ATS SCORE:
    {ats_score}%

    MATCHED SKILLS:
    {', '.join(matched_skills)}

    MISSING SKILLS:
    {', '.join(missing_skills)}

    IMPROVEMENTS:

    - Improvement 1
    - Improvement 2

    LEARNING RESOURCES:

    - Resource Name - Website
    - Resource Name - Website
    - Resource Name - Website

    SUMMARY:
    Write a concise conclusion in 2-3 lines only.

    RULES:

    1. Keep improvements under 15 words each.
    2. Give maximum 2 improvements.
    3. Give maximum 3 learning resources.
    4. Recommend resources only for missing skills.
    5. Use popular and trusted websites.
    6. Summary must be 2-3 lines only.
    7. Do not write long paragraphs.
    8. Do not explain ATS score.
    9. Keep total response under 100 words.
    10. Use bullet points where required.

    RESUME:
    {text_content}

    JOB DESCRIPTION:
    {job_description}
    """
    return prompt