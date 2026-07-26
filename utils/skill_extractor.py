def extract_skills(resume_text):
    """
    Extract skills from resume text using keyword matching.
    """

    skills_database = [

        # Programming Languages
        "python",
        "java",
        "c++",
        "c",
        "javascript",
        "typescript",

        # Databases
        "sql",
        "mysql",
        "mongodb",
        "postgresql",

        # Web
        "html",
        "css",
        "django",
        "flask",
        "fastapi",
        "react",
        "node.js",

        # AI / ML
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "tensorflow",
        "keras",
        "pytorch",
        "scikit-learn",
        "pandas",
        "numpy",

        # Cloud
        "aws",
        "amazon s3",
        "lambda",
        "api gateway",
        "sagemaker",
        "ec2",
        "rds",

        # Tools
        "git",
        "github",
        "docker",
        "linux",
        "postman",
        "rest api",

        # Others
        "data analysis",
        "nlp",
        "excel"
    ]

    resume_text = resume_text.lower()

    found_skills = []

    for skill in skills_database:
        if skill.lower() in resume_text:
            found_skills.append(skill.title())

    return sorted(set(found_skills))