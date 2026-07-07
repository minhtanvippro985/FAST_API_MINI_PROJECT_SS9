from fastapi import FastAPI, HTTPException
from typing import List, Optional
from datetime import datetime

app = FastAPI()

tasks_db = []



@app.post("/tasks")
def create_task(task: dict):
    required_fields = ["title", "description", "assignee", "priority"]
    for field in required_fields:
        if field not in task:
            raise HTTPException(status_code=422, detail=f"Thiếu trường: {field}")
    
    new_task = {
        "id": len(tasks_db) + 1,
        "title": task["title"],
        "description": task["description"],
        "assignee": task["assignee"],
        "priority": task["priority"],
        "status": "todo",
        "created_at": datetime.now().isoformat()
    }
    tasks_db.append(new_task)
    return {"message": "Tạo thành công", "data": new_task}

@app.get("/tasks")
def list_tasks():
    return {"data": tasks_db}

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    # Tìm kiếm cơ bản
    task = next((t for t in tasks_db if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Không tìm thấy task")
    return {"data": task}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, update_data: dict):
    task = next((t for t in tasks_db if t["id"] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Không tìm thấy task")
    
    task.update(update_data)
    return {"message": "Cập nhật thành công", "data": task}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks_db
    new_db = [t for t in tasks_db if t["id"] != task_id]
    
    if len(new_db) == len(tasks_db):
        raise HTTPException(status_code=404, detail="Không tìm thấy task để xóa")
    
    tasks_db = new_db
    return {"message": "Xóa thành công"}

@app.get("/tasks/search")
def search_tasks(keyword: str = None):
    if not keyword:
        return {"data": tasks_db}
    
    results = [t for t in tasks_db if keyword.lower() in t["title"].lower() or keyword.lower() in t["assignee"].lower()]
    return {"data": results}