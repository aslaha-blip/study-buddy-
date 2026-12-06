import gradio as gr
import json
import os

FILE = "sample_data.json"

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        assignments = json.load(f)
else:
    assignments = []

def save_data():
    with open(FILE, "w") as f:
        json.dump(assignments, f, indent=4)

def add_assignment(name, subject, date):
    if not name or not subject or not date:
        return "Please fill in all details."
    assignments.append([name, subject, date, "Pending"])
    save_data()
    return "Assignment added successfully!"

def view_assignments():
    if not assignments:
        return "No assignments found."
    result = ""
    for i in range(len(assignments)):
        result += str(i + 1) + ". " + str(assignments[i]) + "\n"
    return result

def complete_assignment(id):
    try:
        id = int(id)
        if 1 <= id <= len(assignments):
            assignments[id - 1][3] = "Completed"
            save_data()
            return "Assignment marked as completed!"
        return "Invalid ID. Please try again."
    except ValueError:
        return "Please enter a valid number."

with gr.Blocks() as app:
    gr.Markdown("# StudyBuddy - Assignment Tracker")
    gr.Markdown("Student Name: Aslaha M.")

    name = gr.Textbox(label="Assignment Name")
    subject = gr.Textbox(label="Subject")
    date = gr.Textbox(label="Due Date")

    add = gr.Button("Add Assignment")
    message = gr.Textbox(label="Message")
    add.click(add_assignment, [name, subject, date], message)

    view = gr.Button("View Assignments")
    output = gr.Textbox(label="Assignments", lines=8)
    view.click(view_assignments, outputs=output)

    assignment_id = gr.Textbox(label="Assignment ID")
    complete = gr.Button("Mark as Completed")
    result = gr.Textbox(label="Message")
    complete.click(complete_assignment, assignment_id, result)

app.launch(share=True)
