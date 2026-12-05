from flask import Flask, jsonify

app = Flask(__name__)

STUDENTS = [
    {"name": "Aarav", "subject": "Maths", "score": 78},
    {"name": "Diya", "subject": "Maths", "score": 91},
    {"name": "Rohit", "subject": "Maths", "score": 64},
    {"name": "Meera", "subject": "Maths", "score": 85},
    {"name": "Kabir", "subject": "Maths", "score": 47},
    {"name": "Sana", "subject": "Maths", "score": 73},
    {"name": "Arjun", "subject": "Maths", "score": 58},
    {"name": "Nisha", "subject": "Maths", "score": 96},
]


@app.route("/api/scores")
def scores():
    return jsonify(STUDENTS)


if __name__ == "__main__":
    app.run(port=5000)