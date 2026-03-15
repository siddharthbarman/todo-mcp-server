# Author: Siddharth Barman
# Date: 15 March 2026 
# Description: To do item class

from types import *
from datetime import date

class ToDoItem:
    def __init__(self, id: int, title: str, finish_by: date, completed: bool = False):
        self.id = id
        self.title = title
        self.finish_by = finish_by
        self.completed = False        

    def mark_completed(self):
        self.completed = True

    def __str__(self):
        status =  "Completed" if self.completed else "Pending"
        return f"{self.title} -> {status}"