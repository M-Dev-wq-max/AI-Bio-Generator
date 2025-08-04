from flask import Flask, render_template, request
from generate import generate_professional_bio

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        domain = request.form.get('domain')
        degree = request.form.get('degree')
        experience = request.form.get('experience')
        skills = request.form.get('skills')
        hobbies = request.form.get('hobbies')
        keywords = request.form.get('keywords')
        tone = request.form.get('tone')

        bio = generate_professional_bio(domain, degree, experience, skills, hobbies, keywords, tone)
        return render_template('bio_template.html', bio=bio)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
