from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from . import models
from .schemas import CourseCreate
from fastapi import FastAPI, Depends, HTTPException
from .security import get_current_user
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5173",
            "http://127.0.0.1:5173"
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/courses")
def get_courses(db: Session = Depends(get_db)):
    courses = db.query(models.Course).all()
    return courses

models.Base.metadata.create_all(bind=engine)

@app.post("/courses", status_code=201)
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["role"] not in ["instructor", "admin"]:
        raise HTTPException(
            status_code=403,
            detail="Only instructors and admins can create courses"
        )

    new_course = models.Course(
        **course.model_dump(),
        owner_id=int(current_user["user_id"])
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course

@app.put("/courses/{course_id}")
def update_course(
    course_id: int,
    course: CourseCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    existing_course = db.query(models.Course).filter(
        models.Course.id == course_id
    ).first()

    if not existing_course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )
    if current_user["role"] == "student":
        raise HTTPException(
            status_code=403,
            detail="Students cannot update courses"
        )

    if current_user["role"] == "instructor":
        if existing_course.owner_id != int(current_user["user_id"]):
            raise HTTPException(
                status_code=403,
                detail="You can only update your own courses"
            )

    existing_course.title = course.title
    existing_course.description = course.description
    existing_course.instructor = course.instructor
    existing_course.price = course.price

    db.commit()
    db.refresh(existing_course)

    return existing_course

@app.delete("/courses/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    existing_course = db.query(models.Course).filter(
        models.Course.id == course_id
    ).first()

    if not existing_course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    # Students cannot delete courses
    if current_user["role"] == "student":
        raise HTTPException(
            status_code=403,
            detail="Students cannot delete courses"
        )

    # Instructors can delete only their own courses
    if current_user["role"] == "instructor":
        if existing_course.owner_id != int(current_user["user_id"]):
            raise HTTPException(
                status_code=403,
                detail="You can only delete your own courses"
            )

    # Admins can delete any course
    db.delete(existing_course)
    db.commit()

    return {"message": "Course deleted successfully"}

@app.get("/courses/{course_id}")
def get_course_by_id(
    course_id: int,
    db: Session = Depends(get_db)
):
    course = db.query(models.Course).filter(
        models.Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return course