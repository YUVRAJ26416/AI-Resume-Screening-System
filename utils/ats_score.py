def calculate_ats_score(skills, required_skills):

    found = 0
    missing = []

    for skill in required_skills:

        if skill in skills:
            found += 1
        else:
            missing.append(skill)

    score = int((found / len(required_skills)) * 100)

    return score, missing