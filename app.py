from flask import Flask, render_template

app = Flask(__name__)
portfolio = {
    "name": "Vaishnavi",
    "role": "Software Engineer",
    "skills": ["Python", "Java", "JavaScript"],
    "projects": [
        {"name": "Vault Console", "desc": "Security posture visualization tool"},
        {"name": "IntegrationHub", "desc": "Enterprise integration spokes"}
    ],
    "contact": {
        "email": "your@email.com",
        "linkedin": "https://linkedin.com/in/vaishnavi-jinde1",
        "github": "https://github.com/jindevaishnavi"
    }
}
@app.route("/")
def home():
    return render_template("index.html", data=portfolio)

if __name__ == "__main__":
    app.run(debug=True)