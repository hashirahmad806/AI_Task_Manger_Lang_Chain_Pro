from datetime import datetime
from langchain.tools import tool

try:
    from Src.db.db import LocalSession, Todo
except ModuleNotFoundError:
    from db.db import LocalSession, Todo

VALID_STATUSES = ("pending", "in_progress", "done")
VALID_PRIORITIES = ("low", "medium", "high")


def _normalize_choice(value: str, valid_choices: tuple[str, ...]) -> str | None:
    """Return lowercased/trimmed value if in valid_choices, else None."""
    normalized = value.strip().lower()
    return normalized if normalized in valid_choices else None


@tool
def create_todo(title: str, description: str = "", priority: str = "medium", due_date: str = ""):
    """
    Create a new todo item in the database.

    Args:
        title: Short title for the task (required).
        description: Optional detailed note for the task.
        priority: 'low', 'medium', or 'high' (default 'medium').
        due_date: Optional due date of the task, e.g. '28-03-2026'.
    """
    task_priority = _normalize_choice(priority, VALID_PRIORITIES) or "medium"

    with LocalSession() as session:
        todo = Todo(
            title=title,
            description=description,
            priority=task_priority,
            due_date=due_date,
            created_at=datetime.now().strftime("%d-%m-%y %H:%M"),
        )
        session.add(todo)
        session.commit()
        session.refresh(todo)

        return (
            f"Todo created!\n"
            f"Id: {todo.id} | Title: {todo.title} | Priority: {todo.priority}"
        )


@tool
def list_todos(status: str = "all", priority: str = "all"):
    """
    List all todos. Optionally filter by status or priority.

    Args:
        status: 'pending', 'in_progress', 'done', or 'all'.
        priority: 'low', 'medium', 'high', or 'all'.
    """
    status_filter = status.strip().lower()
    priority_filter = priority.strip().lower()

    with LocalSession() as session:
        query = session.query(Todo)

        if status_filter != "all":
            if status_filter not in VALID_STATUSES:
                return f"Invalid status '{status}'. Must be one of: {', '.join(VALID_STATUSES)}, or 'all'."
            query = query.filter(Todo.status == status_filter)

        if priority_filter != "all":
            if priority_filter not in VALID_PRIORITIES:
                return f"Invalid priority '{priority}'. Must be one of: {', '.join(VALID_PRIORITIES)}, or 'all'."
            query = query.filter(Todo.priority == priority_filter)

        todos = query.order_by(Todo.id).all()
        if not todos:
            return "No todos found for your filter values."

        return [todo.to_dict() for todo in todos]


@tool
def update_todos(
    todo_id: int,
    title: str = "",
    description: str = "",
    status: str = "",
    priority: str = "",
    due_date: str = "",
):
    """
    Update an existing todo by its ID. Only provide the fields you want to change.

    Args:
        todo_id: ID of the todo to update (required).
        title: New title (leave empty to keep current).
        description: New description (leave empty to keep current).
        status: New status — 'pending', 'in_progress', or 'done'.
        priority: New priority — 'low', 'medium', or 'high'.
        due_date: New due date, e.g. '2025-12-25'.
    """
    with LocalSession() as session:
        todo = session.get(Todo, todo_id)
        if not todo:
            return f"Todo with id {todo_id} not found."

        if status:
            normalized_status = _normalize_choice(status, VALID_STATUSES)
            if not normalized_status:
                return f"Invalid status '{status}'. Must be one of: {', '.join(VALID_STATUSES)}."
            todo.status = normalized_status

        if priority:
            normalized_priority = _normalize_choice(priority, VALID_PRIORITIES)
            if not normalized_priority:
                return f"Invalid priority '{priority}'. Must be one of: {', '.join(VALID_PRIORITIES)}."
            todo.priority = normalized_priority

        if title:
            todo.title = title
        if description:
            todo.description = description
        if due_date:
            todo.due_date = due_date

        session.commit()
        session.refresh(todo)

        return f"Todo {todo.id} updated!\n{todo.to_dict()}"


@tool
def delete_todo(todo_id: int):
    """
    Permanently delete a todo by its ID.

    Args:
        todo_id: ID of the todo to delete (required).
    """
    with LocalSession() as session:
        todo = session.get(Todo, todo_id)
        if not todo:
            return f"Todo with id {todo_id} not found."

        title = todo.title
        session.delete(todo)
        session.commit()

        return f"Todo #{todo_id} ({title}) deleted successfully!"
