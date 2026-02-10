from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

ROLES = {
    "data engineer": {
        "summary": {"salary": "₹18–22 LPA", "growth": "High", "demand": "Very High"},
        "skills": [
            {"name": "Python", "demand": 90},
            {"name": "SQL", "demand": 85},
            {"name": "Spark", "demand": 75},
            {"name": "AWS", "demand": 80},
            {"name": "Airflow", "demand": 65}
        ],
        "salary_trend": [8, 10, 13, 16, 20],
        "demand_trend": [65, 70, 78, 85, 92]
    },

    "frontend developer": {
        "summary": {"salary": "₹10–14 LPA", "growth": "Medium", "demand": "High"},
        "skills": [
            {"name": "JavaScript", "demand": 85},
            {"name": "React", "demand": 80},
            {"name": "CSS", "demand": 75},
            {"name": "UI/UX", "demand": 70}
        ],
        "salary_trend": [6, 7, 9, 11, 13],
        "demand_trend": [70, 72, 75, 78, 80]
    },

    "backend developer": {
        "summary": {"salary": "₹14–18 LPA", "growth": "High", "demand": "High"},
        "skills": [
            {"name": "Node.js", "demand": 85},
            {"name": "Java", "demand": 80},
            {"name": "Databases", "demand": 75},
            {"name": "APIs", "demand": 78}
        ],
        "salary_trend": [7, 9, 12, 15, 18],
        "demand_trend": [68, 72, 77, 83, 88]
    },

    "machine learning engineer": {
        "summary": {"salary": "₹20–28 LPA", "growth": "Very High", "demand": "High"},
        "skills": [
            {"name": "Python", "demand": 90},
            {"name": "TensorFlow", "demand": 80},
            {"name": "PyTorch", "demand": 78},
            {"name": "Math", "demand": 70}
        ],
        "salary_trend": [10, 14, 18, 22, 26],
        "demand_trend": [60, 65, 72, 80, 88]
    },

    "devops engineer": {
        "summary": {"salary": "₹16–22 LPA", "growth": "High", "demand": "High"},
        "skills": [
            {"name": "Docker", "demand": 85},
            {"name": "Kubernetes", "demand": 80},
            {"name": "CI/CD", "demand": 78},
            {"name": "AWS", "demand": 82}
        ],
        "salary_trend": [8, 11, 14, 18, 22],
        "demand_trend": [65, 70, 76, 83, 89]
    },

    "data analyst": {
        "summary": {"salary": "₹8–12 LPA", "growth": "Medium", "demand": "High"},
        "skills": [
            {"name": "Excel", "demand": 85},
            {"name": "SQL", "demand": 80},
            {"name": "Power BI", "demand": 78},
            {"name": "Python", "demand": 70}
        ],
        "salary_trend": [5, 6, 8, 10, 12],
        "demand_trend": [70, 72, 74, 76, 78]
    }
}


@app.route("/api/role/<role>")
def get_role(role):
    data = ROLES.get(role.lower())
    if not data:
        return jsonify({"error": "Role not found"}), 404
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
