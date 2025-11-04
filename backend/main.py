from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from models import Todo, TodoUpdate
from database import read_todos, write_todos, get_next_id
import os

app = FastAPI(title="Todo List API")

# CORS Setup - Yeh lines zaroori hain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Saare websites ko allow karega
    allow_credentials=True,
    allow_methods=["*"],  # Saare HTTP methods allow
    allow_headers=["*"],  # Saare headers allow
)

# Baaki code same...

# Get the current directory path
current_dir = os.path.dirname(os.path.abspath(__file__))
frontend_dir = os.path.join(current_dir, '../frontend')

# Routes
@app.get("/")
async def read_index():
    index_path = os.path.join(frontend_dir, 'index.html')
    return FileResponse(index_path)

@app.get("/todos")
async def get_all_todos():
    """Get all todos"""
    return read_todos()

@app.post("/todos")
async def create_todo(todo: Todo):
    """Create a new todo"""
    todos = read_todos()
    
    # Create new todo with ID
    new_todo = todo.dict()
    new_todo['id'] = get_next_id()
    
    todos.append(new_todo)
    
    if write_todos(todos):
        return new_todo
    else:
        raise HTTPException(status_code=500, detail="Failed to save todo")

@app.put("/todos/{todo_id}")
async def update_todo(todo_id: str, todo_update: TodoUpdate):
    """Update a todo"""
    todos = read_todos()
    
    # Find the todo to update
    todo_index = None
    for i, todo in enumerate(todos):
        if todo['id'] == todo_id:
            todo_index = i
            break
    
    if todo_index is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    # Update the todo
    update_data = {k: v for k, v in todo_update.dict().items() if v is not None}
    todos[todo_index].update(update_data)
    
    if write_todos(todos):
        return todos[todo_index]
    else:
        raise HTTPException(status_code=500, detail="Failed to update todo")

@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: str):
    """Delete a todo"""
    todos = read_todos()
    
    # Find the todo to delete
    new_todos = [todo for todo in todos if todo['id'] != todo_id]
    
    # Check if todo was found and deleted
    if len(new_todos) == len(todos):
        raise HTTPException(status_code=404, detail="Todo not found")
    
    if write_todos(new_todos):
        return {"message": "Todo deleted successfully"}
    else:
        raise HTTPException(status_code=500, detail="Failed to delete todo")

# Serve static files (CSS) with correct path
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)

