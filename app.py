from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)

# Store assignments while the app is running

assignments_list = []

@app.route("/")
def home():
  return render_template("index.html")

@app.route("/assignments", methods=["GET", "POST"])
def assignments():
  if request.method == "POST":
    assignment = request.form.get("assignment")
    class_name = request.form.get("class_name")
    due_date = request.form.get("due_date")
    if assignment and class_name and due_date:
      assignments_list.append({
      "assignment": assignment,
      "class_name": class_name,
      "due_date": due_date
      })
    return redirect(url_for("assignments"))
  
      return render_template(
        "assignments.html",
        assignments=assignments_list
    )

@app.route("/progress")
def progress():
    return render_template("progress.html")

if __name__ == "__main__":
  app.run(debug=True)
