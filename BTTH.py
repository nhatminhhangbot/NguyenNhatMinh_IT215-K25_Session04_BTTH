from fastapi import FastAPI
from typing import Optional
app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


@app.get("/courses")
async def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }


@app.get("/courses/search")
async def search_courses(mode: Optional[str] = None, category: Optional[str] = None):
    filtered_result = courses
    if mode:
        filtered_result = [
            course for course in filtered_result if course["mode"].lower() == mode.lower()]

    if category:
        filtered_result = [
            course for course in filtered_result if course["category"].lower() == category.lower()]

    return {
        "message": "Tìm kiếm khóa học thành công",
        "data": filtered_result
    }


@app.get("/courses/{course_id}")
async def get_course_detail(course_id: int):
    course = next((c for c in courses if c["id"] == course_id), None)

    if course:
        return {
            "message": "Tìm thấy khóa học",
            "data": course
        }
    return {"message": "Không tìm thấy khóa học"}
