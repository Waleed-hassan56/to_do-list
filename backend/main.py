from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from models import Todo, TodoUpdate
from database import read_todos, write_todos, get_next_id
import os

app = FastAPI(title="Todo List API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Path setup
current_dir = os.path.dirname(os.path.abspath(__file__))
frontend_dir = os.path.join(current_dir, "../frontend")

@app.get("/")
async def read_index():
    index_path = os.path.join(frontend_dir, "index.html")
    return FileResponse(index_path)

@app.get("/todos")
async def get_all_todos():
    return read_todos()

@app.post("/todos")
async def create_todo(todo: Todo):
    todos = read_todos()
    new_todo = todo.dict()
    new_todo["id"] = get_next_id()
    todos.append(new_todo)
    if write_todos(todos):
        return new_todo
    raise HTTPException(status_code=500, detail="Failed to save todo")

@app.put("/todos/{todo_id}")
async def update_todo(todo_id: str, todo_update: TodoUpdate):
    todos = read_todos()
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            update_data = {k: v for k, v in todo_update.dict().items() if v is not None}
            todos[i].update(update_data)
            if write_todos(todos):
                return todos[i]
            raise HTTPException(status_code=500, detail="Failed to update todo")
    raise HTTPException(status_code=404, detail="Todo not found")

@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: str):
    todos = read_todos()
    new_todos = [todo for todo in todos if todo["id"] != todo_id]
    if len(new_todos) == len(todos):
        raise HTTPException(status_code=404, detail="Todo not found")
    if write_todos(new_todos):
        return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=500, detail="Failed to delete todo")

# Serve static files
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

# ✅ Render entry point
if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 10000))  # Render provides PORT automatically
    uvicorn.run(app, host="0.0.0.0", port=port)
