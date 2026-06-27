# BÁO CÁO PHÂN TÍCH
# 1. Input: danh sách students
# 2. Output: danh sách sinh viên đang học kèm message
# 3. Điều kiện: status == "active"
# 4. Xử lý: lọc sinh viên active -> kiểm tra danh sách -> trả kết quả

# TRIỂN KHAI CODE
from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]
@app.get("/students/active")
def get_active_students():
    active_students = []
    for student in students:
        if student["status"] == "active":
            active_students.append(student)
    if len(active_students) == 0:
        return {"message": "Không có sinh viên đang học", "data": []}
    return {"message": "Danh sách sinh viên đang học", "data": active_students}
