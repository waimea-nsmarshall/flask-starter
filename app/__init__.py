#===========================================================
# APP NAME HERE
# By YOUR NAME HERE
#===========================================================

from flask import Flask, request, session, render_template, flash, redirect, send_file, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from os import getenv
from io import BytesIO
import html
from app.helpers import *


# Create the app
app = Flask(__name__)


#===========================================================
# App Routes Handlers
#===========================================================

#-----------------------------------------------------------
# Creature list page - Show all the creatures
#-----------------------------------------------------------
@app.get("/")
def show_all_tasks():
    with connect_db() as db:
        sql = """
            SELECT id, priority, name, complete
            FROM tasks
        """
        params = ()
        tasks = db.execute(sql, params).fetchall()

        return render_template("pages/task_list.jinja", tasks=tasks)


#-----------------------------------------------------------
# Help page - Show some help
#-----------------------------------------------------------
@app.get("/help")
def show_help():

    flash("Flash test message")
    flash("Flash test message with a longer bit of text")
    flash("Success test message", "success")
    flash("Error test message", "error")

    return render_template("pages/help.jinja")


#-----------------------------------------------------------
# New Task Form
#-----------------------------------------------------------
@app.get("/task/new")
def show_task_form():
    return render_template("pages/welcome.jinja")

#-----------------------------------------------------------
# Handle the Task Form Data
#-----------------------------------------------------------
@app.post("/task/new")
def process_task_form():
    # Get the form data
    priority = request.form.get("priority", "unknown").strip()
    name = request.form.get("name", "unknown").strip()

    # Connect to the DB
    with connect_db() as db:
        sql = """
             INSERT INTO tasks (priority, name)
             VALUES (?, ?)
        """
        params = (priority, name)

        # Run the query
        db.execute(sql, params)


        flash (f"{name} added successfully")

        return redirect("/tasks")



#-----------------------------------------------------------
# Task deletion - Delete a Task via ID
#-----------------------------------------------------------
@app.get("/task/<int:id>/delete")
def delete_a_task(id):
    with connect_db() as db:
        # Delete the task using its ID
        sql = """
            DELETE FROM tasks
            WHERE id=?
        """
        params = (id,)
        db.execute(sql, params)

        # Back to the list
        flash("Task deleted", "success")
        return redirect("/tasks")





#===========================================================
# Configure the app
#===========================================================
load_dotenv()
app.config.from_prefixed_env()
init_logging(app)
init_text_filters(app)
init_date_filters(app)
init_error_handlers(app)
init_database()
register_commands(app)

