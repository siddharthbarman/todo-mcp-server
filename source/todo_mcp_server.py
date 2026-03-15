# Author: Siddharth Barman
# Date: 15 March 2026 
# Description: This code sets up a simple MCP server which allows interacting with to do items.

from todo_item import ToDoItem
from mcp.server.fastmcp import FastMCP
from datetime import date, datetime


# Globals
mcp = FastMCP("ToDo MCP Server")
last_item_id = 0
todo_items: dict[int, ToDoItem] = {}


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


# Tool example
@mcp.tool()
def mark_as_completed(item_id: int):
    if item_id in todo_items:
        todo_items[item_id].mark_completed()
        return f"Marked item {item_id} as completed."
    else:
        return f"Item with id {item_id} not found."    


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


if __name__ == "__main__":    
    item = ToDoItem(id=get_next_item_id(), title="Finish creating the MCP server", finish_by=date(2026, 3, 20), completed=False)
    todo_items[item.id] = item
    mcp.run()
    