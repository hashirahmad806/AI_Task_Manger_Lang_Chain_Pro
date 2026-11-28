from langchain.tools import toordinal
from db import LocalSession ,Todo 

@tool

def create_todo(title:str , description:str="" ,priority:str="medium" ,due_date:str=""):
    """"
    Args:
        title: short title for the task  (required)
        descriptive :Optional detailed  note of the task
        priority :'low' , 'medium' , 'high  (default medium )
        due_date : Optional due date of task   e.g 28-03-2026 
    """

    task_priority= "medium"
    if priority.lower() in ['lower' ,'high' ,'medium'] :
        task_priority =priority

    
    with LocalSession() as session :
        todo=Todo(
            title=title,
            description=description,
            priority=task_priority,
            due_date=due_date,
            created_at = datetime.now().strftime("%d-%m-%y %H:%M"),
            )

    session.add(todo)
    session.commit()
    session.refresh(todo)

    return f"""
        Todo created !
        Id : {todo.id} | Title : {todo.title} | Priority :{todo.priority}

        """


@tool

def list_todos() :
    pass


def update_todos() :
    """"""

def delete_todos():
    """"""