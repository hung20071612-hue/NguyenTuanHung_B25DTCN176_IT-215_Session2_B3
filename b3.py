from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]
@app.get("/student/active")
def display_student_active():
    data = []
    for i in students:
        if i["status"] == "active":
            data.append({i["id"],i["name"],i["status"]})
    if not data:
        return {
    "message": "Không có sinh viên đang học",
    "data": []
}
    return {
    "message": "Danh sách sinh viên đang học",
    "data": data
}