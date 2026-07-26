def generate_feedback(score, missing_skills):

    if score >= 85:
        feedback = "Excellent Resume! Your profile matches the selected job role very well."

    elif score >= 70:
        feedback = "Good Resume. Adding a few missing skills can significantly improve your ATS score."

    elif score >= 50:
        feedback = "Average Resume. You should improve your technical skills and update your resume."

    else:
        feedback = "Your resume needs significant improvement for this role."

    suggestions = []

    for skill in missing_skills:
        suggestions.append(f"Learn and add {skill} to your resume.")

    return feedback, suggestions