from fastapi import FastAPI

app = FastAPI()

# Danh sách dữ liệu giả lập
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    # Lọc danh sách sinh viên có status là "active"
    active_students = [s for s in students if s["status"] == "active"]
    
    # Kiểm tra nếu không có sinh viên nào
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    
    # Trả về kết quả nếu tìm thấy
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }