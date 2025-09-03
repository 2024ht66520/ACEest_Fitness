from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

# In-memory database for workouts
workouts = []

# Home page with form and list of workouts
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        workout = request.form.get("workout")
        duration = request.form.get("duration")
        if not workout or not duration:
            return "Please provide both workout and duration.", 400
        try:
            duration = int(duration)
        except ValueError:
            return "Duration must be a number.", 400
        workouts.append({"workout": workout, "duration": duration})
        return redirect(url_for("home"))

    html = '''
    <h1>ACEest Fitness Tracker</h1>
    <form method="POST">
        Workout: <input type="text" name="workout"><br>
        Duration (minutes): <input type="text" name="duration"><br>
        <input type="submit" value="Add Workout">
    </form>
    <h2>Logged Workouts:</h2>
    <ul>
        {% for entry in workouts %}
            <li>{{ entry.workout }} - {{ entry.duration }} minutes</li>
        {% else %}
            <li>No workouts logged yet.</li>
        {% endfor %}
    </ul>
    '''
    return render_template_string(html, workouts=workouts)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
