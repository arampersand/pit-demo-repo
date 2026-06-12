"""Simple API for task management — has intentional bugs for demo."""

from flask import Flask, request, jsonify

app = Flask(__name__)

tasks = []


@app.route("/tasks", methods=["GET"])
def list_tasks():
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    # BUG: no validation — missing title crashes
    task = {
        "id": len(tasks),
        "title": data["title"],
        "done": False,
    }
    tasks.append(task)
    return jsonify(task), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    # BUG: no bounds checking — index out of range
    task = tasks[task_id]
    data = request.get_json()
    task["done"] = data.get("done", task["done"])
    task["title"] = data.get("title", task["title"])
    return jsonify(task)


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    # BUG: uses remove() with index instead of pop — wrong behavior
    tasks.remove(tasks[task_id])
    return "", 204


# BUG: runs in debug mode in "production"
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
