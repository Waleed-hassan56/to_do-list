import json
import os
from typing import List, Dict, Any

JSON_FILE = 'data.json'

def read_todos() -> List[Dict[str, Any]]:
    """Read todos from JSON file"""
    try:
        if os.path.exists(JSON_FILE):
            with open(JSON_FILE, 'r') as f:
                return json.load(f)
        return []
    except Exception:
        return []
    
def write_todos(todos: List[Dict[str, Any]]) -> bool:
    """Write todos to JSON file"""
    try:
        with open(JSON_FILE, 'w') as f:
            json.dump(todos, f, indent=4)
        return True
    except Exception:
        return False
    
def get_next_id():
    """Generate a simple ID for new todos"""  # Quote missing tha
    todos = read_todos()
    if not todos:
        return '1'
    max_id = max(int(todo['id']) for todo in todos)
    return str(max_id + 1)