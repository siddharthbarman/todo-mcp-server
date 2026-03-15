# Author: Siddharth Barman
# Date: 15 March 2026 
# Description: This code sets up a simple MCP server which allows interacting with to do items.

from todo_item import ToDoItem
from mcp.server.fastmcp import FastMCP
from datetime import date, datetime
import json
import logging
import os


# Configure logging
LOG_FILE = os.path.join(os.environ["TEMP"], "todo_server.log")
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE)        
    ]
)
logger = logging.getLogger(__name__)


# Globals
mcp = FastMCP("ToDo MCP Server")
last_item_id = 0
todo_items: dict[int, ToDoItem] = {}
TODO_FILE = os.path.join(os.environ["TEMP"], "todos.json")


def get_next_item_id():
    global last_item_id
    last_item_id += 1
    return last_item_id


# Tool example
@mcp.tool()
def add_todo_items(reminder_item: str, finish_by: str = None) -> None:
    logger.info(f"Adding to-do item: '{reminder_item}' with finish by: {finish_by}")
    if finish_by:
        finish_by = datetime.strptime(finish_by, "%Y-%m-%d").date()
    todo_item = ToDoItem(id=get_next_item_id(), title=reminder_item, finish_by=finish_by)
    todo_items[todo_item.id] = todo_item
    save_todos_to_file()


# Tool example
@mcp.tool()
def mark_as_completed(item_id: int):
    logger.info(f"Attempting to mark item {item_id} as completed")
    if item_id in todo_items:
        todo_items[item_id].mark_completed()
        logger.info(f"Successfully marked item {item_id} as completed")
        save_todos_to_file()
        return f"Marked item {item_id} as completed."
    else:
        logger.warning(f"Item with id {item_id} not found")
        return f"Item with id {item_id} not found."    


@mcp.tool() 
def list_todos() -> list:
    """Returns all to-do items."""
    logger.info(f"Listing {len(todo_items)} to-do items")
    return [
        {"id": item.id, "title": item.title, "completed": item.completed, "finish_by": item.finish_by.isoformat() if item.finish_by else None}
        for item in todo_items.values()
    ]


# Todo resource 
@mcp.resource("todos://list")
def get_todos():
    logger.info("Accessing todos resource")
    return [
        {"id": item.id, "title": item.title, "completed": item.completed, "finish_by": item.finish_by.isoformat() if item.finish_by else None}
        for item in todo_items.values()
    ]


def save_todos_to_file():
    logger.info(f"Saving {len(todo_items)} todos to file: {TODO_FILE}")
    try:
        with open(TODO_FILE, "w") as f:
            json.dump([
                {"id": item.id, "title": item.title, "completed": item.completed, "finish_by": item.finish_by.isoformat() if item.finish_by else None}
                for item in todo_items.values()
            ], f)
        logger.info("Todos saved successfully")
    except Exception as e:
        logger.error(f"Error saving todos to file: {e}")


def load_todos_from_file():
    global last_item_id
    logger.info(f"Loading todos from file: {TODO_FILE}")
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
        logger.info(f"Loaded {len(items)} todos from file")
    except FileNotFoundError:
        logger.info("Todo file not found, starting with empty list")
    except Exception as e:
        logger.error(f"Error loading todos from file: {e}")


if __name__ == "__main__":    
    load_todos_from_file()     
    logger.info("Starting MCP server")
    mcp.run()
    