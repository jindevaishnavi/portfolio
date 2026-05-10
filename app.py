from flask import Flask, render_template

app = Flask(__name__)
portfolio = {
    "name": "Vaishnavi",
    "role": "Software Engineer @ ServiceNow",
    "about": "Platform Security engineer building Vault Console — a security posture visualization product. Actively exploring Machine Learning Engineering.",
    "skills": [
        "Python", "Java", "JavaScript",
        "REST APIs", "Flask", "Playwright",
        "TestNG", "Selenium"
    ],
    "projects": [
        {
            "name": "Vault Console",
            "desc": "Security posture visualization product built on ServiceNow's UXF/UI Builder framework.",
            "link": ""
        },
        {
            "name": "IntegrationHub Spokes",
            "desc": "Built enterprise spokes for OneLogin, SharePoint and OneDrive on ServiceNow.",
            "link": ""
        },
        {
            "name": "Portfolio Website",
            "desc": "This portfolio — built with Python and Flask, hosted on Render.",
            "link": ""
        }
    ],
    "contact": {
        "email": "your@email.com",
        "linkedin": "https://linkedin.com/in/yourprofile",
        "github": "https://github.com/yourprofile"
    }
}
@app.route("/")
def home():
    return render_template("index.html", data=portfolio)

if __name__ == "__main__":
    app.run(debug=True)