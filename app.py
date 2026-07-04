from flask import Flask, render_template

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret-key"

PROFILE = {
    "name": "Vijay Vaishnav",
    "role": "Data Scientist & AI Developer",
    "location": "Indore, India",
    "status": "Open to new work",
    "email": "vijayvaishnav101@gmail.com",
    "github": "https://github.com/vijayvaishnav1011",
    "linkedin": "https://www.linkedin.com/in/vijayvaishnav1011/",
    "resume_url": "#",
    "bio_short": (
        "I build data pipelines and machine learning systems that turn "
        "messy data into decisions from notebooks to production APIs."
    ),
    "bio_long": (
        "I am a Python developer who works on data science and applied "
        "machine learning. I clean data, train models, and ship simple "
        "Flask apps that people can actually use."
    ),
}

PROJECTS = [
    {
        "name": "Algo_Trading_Automatio.py",
        "title": "Algo Predictor",
        "desc": "A simple machine learning project that predicts churn risk from usage data.",
        "stack": ["Python", "scikit-learn", "Flask", "Docker"],
        "github": "#",
        "demo": "#",
    },
    {
        "name": "sales_forecast.ipynb",
        "title": "Sales Forecasting",
        "desc": "A forecasting project that looks at past sales and predicts future demand.",
        "stack": ["Python", "PyTorch", "Pandas", "Plotly"],
        "github": "#",
        "demo": "#",
    },
    {
        "name": "doc_qa_bot.py",
        "title": "Document Q&A Bot",
        "desc": "A small bot that reads documents and answers questions from them.",
        "stack": ["Python", "LangChain", "FAISS", "Flask"],
        "github": "#",
        "demo": "#",
    },
]

SKILLS = [
    {"name": "Python", "level": 95},
    {"name": "Flask", "level": 90},
    {"name": "Machine Learning", "level": 88},
    {"name": "Data Analysis", "level": 92},
]

TIMELINE = [
    {"period": "2024 – present", "role": "Data Scientist", "org": "Company Name"},
    {"period": "2022 – 2024", "role": "ML Engineer", "org": "Previous Company"},
    {"period": "2021 – 2022", "role": "Python Developer", "org": "Earlier Company"},
]


@app.route("/")
def index():
    return render_template(
        "index.html",
        profile=PROFILE,
        projects=PROJECTS,
        skills=SKILLS,
        timeline=TIMELINE,
    )


if __name__ == "__main__":
    app.run(debug=True)
