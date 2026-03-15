# Author: Siddharth Barman
# Date: 15 March 2026 
# Description: This code sets up a simple MCP server which allows interacting with to do items.

from todo_item import ToDoItem
from mcp.server.fastmcp import FastMCP
from datetime import date, datetime
import json

# Globals
mcp = FastMCP("ToDo MCP Server")
last_item_id = 0
todo_items: dict[int, ToDoItem] = {}
TODO_FILE = "D:\\Work\\Github\\todo-mcp-server\\source\\todos.json"

def get_next_item_id():
    global last_item_id
    last_item_id += 1
    return last_item_id


# Tool example
@mcp.tool()
def add_todo_items(reminder_item: str, finish_by: str = None) -> None:
    print(f"Adding to-do item: {reminder_item} with finish by: {finish_by}")
    if finish_by:
        finish_by = datetime.strptime(finish_by, "%Y-%m-%d").date()
    todo_item = ToDoItem(id=get_next_item_id(), title=reminder_item, finish_by=finish_by)
    todo_items[todo_item.id] = todo_item
    save_todos_to_file()


# Tool example
@mcp.tool()
def mark_as_completed(item_id: int):
    if item_id in todo_items:
        todo_items[item_id].mark_completed()
        return f"Marked item {item_id} as completed."
    else:
        return f"Item with id {item_id} not found."    


@mcp.tool() 
def list_todos() -> list:
    """Returns all to-do items."""
    return [
        {"id": item.id, "title": item.title, "completed": item.completed, "finish_by": item.finish_by.isoformat() if item.finish_by else None}
        for item in todo_items.values()
    ]


# Todo resource 
@mcp.resource("todos://list")
def get_todos():
    return [
        {"id": item.id, "title": item.title, "completed": item.completed, "finish_by": item.finish_by.isoformat() if item.finish_by else None}
        for item in todo_items.values()
    ]

# Prompt example
@mcp.prompt()
def explain_code(code: str) -> str:
    return f"Explain this Python code:\n{code}"


def save_todos_to_file():
    with open(TODO_FILE, "w") as f:
        json.dump([
            {"id": item.id, "title": item.title, "completed": item.completed, "finish_by": item.finish_by.isoformat() if item.finish_by else None}
            for item in todo_items.values()
        ], f)


def load_todos_from_file():
    global last_item_id
    try:
        with open(TODO_FILE, "r") as f:
            items = json.load(f)
            for item_data in items:
                item = ToDoItem(
                    id=item_data["id"],
                    title=item_data["title"],
                    completed=item_data["completed"],
                    finish_by=datetime.strptime(item_data["finish_by"], "%Y-%m-%d").date() if item_data["finish_by"] else None
                )
                todo_items[item.id] = item
                last_item_id = max(last_item_id, item.id)
    except FileNotFoundError:
        pass


if __name__ == "__main__":    
    load_todos_from_file()     
    mcp.run()
    