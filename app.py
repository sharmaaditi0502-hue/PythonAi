from flask import Flask, render_template, request, redirect, url_for
from models import Task, session
from ai_utils import get_task_suggestion
import matplotlib.pyplot as plt
import os
 

app = Flask(__name__)

# Home page - show all tasks
@app.route('/')
def index():
    tasks = session.query(Task).all()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        new_task = Task(title=title, description=description)
        session.add(new_task)
        session.commit()
        return redirect(url_for('index'))
    return render_template('add_task.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_task(id):
    task = session.query(Task).filter_by(id=id).first()
    if request.method == 'POST':
        task.title = request.form['title']
        task.description = request.form['description']
        task.status = request.form['status']
        session.commit()
        return redirect(url_for('index'))
    return render_template('edit_task.html', task=task)

# Delete task
@app.route('/delete/<int:id>')
def delete_task(id):
    task = session.query(Task).filter_by(id=id).first()
    session.delete(task)
    session.commit()
    return redirect(url_for('index'))

# AI suggestion for a task
@app.route('/ai-suggest/<int:id>')
def ai_suggest(id):
    task = session.query(Task).filter_by(id=id).first()
    suggestion = get_task_suggestion(task.description)
    return render_template('edit_task.html', task=task, ai_suggestion=suggestion)
@app.route('/status-chart')
def status_chart():
    tasks = session.query(Task).all()
    pending = sum(1 for t in tasks if t.status == "Pending")
    completed = sum(1 for t in tasks if t.status == "Completed")

    # Avoid NaN when no tasks
    if pending == 0 and completed == 0:
        return render_template('index.html', tasks=tasks, chart_url=None, message="No tasks yet to show chart!")

    # Plot pie chart
    labels = ['Pending', 'Completed']
    sizes = [pending, completed]
    colors = ['#ff9999','#66b3ff']
    plt.figure(figsize=(4,4))
    plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    plt.axis('equal')

    # Save chart to static folder
    chart_path = os.path.join('static', 'task_chart.png')
    plt.savefig(chart_path)
    plt.close()

    return render_template('index.html', tasks=tasks, chart_url=chart_path)



if __name__ == '__main__':
    app.run(debug=True)
