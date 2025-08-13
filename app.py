from flask import Flask, request
from config import Config
from models import db, User, ToDo
from helpers import success_response, error_response

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

# Users
@app.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    data = [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "created_at": user.created_at,
            "updated_at": user.updated_at
        }
        for user in users
    ]
    return success_response("List of users", data)

@app.route("/users", methods=["POST"])
def add_user():
    try:
        data = request.get_json()
        name = data.get("name")
        email = data.get("email")

        if not name or name.strip() == "":
            return error_response("Name is required", 400)
        if not email or email.strip() == "":
            return error_response("Email is required", 400)

        if User.query.filter_by(name=name).first():
            return error_response("Name already exists", 400)

        new_user = User(name=name, email=email)
        db.session.add(new_user)
        db.session.commit()

        return success_response("User created successfully", {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }, 201)

    except Exception as e:
        return error_response(str(e), 400)

# ToDos
@app.route("/todos", methods=["GET"])
def get_todos():
    todos = ToDo.query.all()
    data = [
        {
            "id": todo.id,
            "name": todo.name,
            "is_active": todo.is_active,
            "user_id": todo.user_id,
            "created_at": todo.created_at,
            "updated_at": todo.updated_at
        }
        for todo in todos
    ]
    return success_response("List of todos", data)

@app.route("/todos", methods=["POST"])
def add_todo():
    try:
        data = request.get_json()
        name = data.get("name")
        user_id = data.get("user_id")

        if not name or name.strip() == "":
            return error_response("Name is required", 400)
        if not user_id:
            return error_response("User ID is required", 400)

        user = User.query.get(user_id)
        if not user:
            return error_response("User not found", 404)

        new_todo = ToDo(name=name, user_id=user_id)
        db.session.add(new_todo)
        db.session.commit()

        return success_response("ToDo created successfully", {
            "id": new_todo.id,
            "name": new_todo.name,
            "is_active": new_todo.is_active,
            "user_id": new_todo.user_id
        }, 201)

    except Exception as e:
        return error_response(str(e), 400)

@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    todo = ToDo.query.get(todo_id)
    if not todo:
        return error_response("ToDo not found", 404)

    db.session.delete(todo)
    db.session.commit()
    return success_response("ToDo deleted successfully", None, 200)

# Main
if __name__ == "__main__":
    app.run(debug=True)
