import requests
import matplotlib.pyplot as plt

# mockapi link 
url = "https://6b125fe9346a7b14ea74e055.mockapi.io/api/v1/students"

response = requests.get(url)
students = response.json()

names = []
scores = []
total = 0

for student in students:
    name = student["name"]
    score = student["score"]

    names.append(name)
    scores.append(score)
    total = total + score

if len(scores) > 0:
    average = total / len(scores)
    print("Average score:", average, "/ 100")

    # simple bar chart of all scores
    plt.bar(names, scores)
    plt.title("Student Scores")
    plt.xlabel("Students")
    plt.ylabel("Score")
    plt.ylim(0, 100)

    plt.savefig("scores_chart.png")
    plt.show()
