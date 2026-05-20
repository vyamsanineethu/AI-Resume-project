from flask import Flask, render_template, request
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pdfplumber

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():

    file = request.files.get('resume')
    job_description = request.form['job_description']

    text = ""

    
    with pdfplumber.open(file.stream) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    
    skills_list = ["python", "flask", "html", "css", "sql", "nlp"]

    found_skills = []
    lower_text = text.lower()

    for skill in skills_list:
        if skill.lower() in lower_text:
            found_skills.append(skill)

    
    ats_score = len(found_skills) * 10
    if ats_score > 100:
        ats_score = 100

    job_match = len(found_skills) * 12
    if job_match > 100:
        job_match = 100

    
    return render_template(
        "result.html",
        ats_score=ats_score,
        job_match=job_match,
        skills=found_skills
        
    )
if __name__ == "__main__":
    app.run(debug=True)