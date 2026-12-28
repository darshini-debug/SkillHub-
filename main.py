from fastapi import FastAPI,Depends,HTTPException, status
from sqlalchemy.orm import Session
from database import engine,Base,SessionLocal
from models import User,Course
from schemas import UserCreate, UserLogin, CourseCreate
from security import hash_password, verify_password, create_access_token
import models
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from security import verify_access_token
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app =FastAPI(title ="skill Hub API")
app.add_middleware(CORSMiddleware,
                   allow_origins=["http://localhost:5173"],
                   allow_credentials=True,
                   allow_methods=["*"],
                   allow_headers=["*"],
                   )

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
security_schema =HTTPBearer()
def get_current_user(credentials:HTTPAuthorizationCredentials = Depends(security_schema),db:Session = Depends(get_db)):
    token = credentials.credentials
    user_id =verify_access_token(token)

    if user_id is None:
        raise HTTPException(status_code=401,detail="Invalid or expired token")
    user =db.query(User).filter(User.id ==user_id).first()

    if user is None:
        raise HTTPException(status_code=401,detail="User not found")

    return user
@app.get("/")
def home():
    return {"message":"Welcome to Skill hub"}

@app.post("/auth/register",status_code=status.HTTP_201_CREATED)
def register_user(user:UserCreate,db:Session=Depends(get_db)):
    existing_user =db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="Email already registerd")

    new_user =User(name=user.name, email=user.email,password_hash= hash_password(user.password))

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return{
        "message":"User registred successfully",
        "user_id":new_user.id,
        "name":new_user.name,
        "email":new_user.email
    }
@app.post("/auth/login")
def login_user(user: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(user.password, existing_user.password_hash):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={"sub": str(existing_user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@app.post("/courses" ,status_code=status.HTTP_201_CREATED)
def create_course(course:CourseCreate,db:Session=Depends(get_db),current_user :User =Depends(get_current_user)):
    new_course =Course(title =course.title,description=course.description,instructor=course.instructor,price=course.price)
    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return {
        "message":"Course created successfully",
        "course_id":new_course.id,
        "title":new_course.title,
    }

@app.get("/courses")
def get_courses(db:Session =Depends(get_db)):
    courses =db.query(Course).all()
    return courses

@app.get("/courses/{course_id}")
def get_course(course_id:int ,db:Session=Depends(get_db)):
    course =db.query(Course).filter(Course.id ==course_id).first()

    if not course:
        raise HTTPException(status_code=404,detail="course not found")
    return course

@app.put("/courses/{course_id}")
def update_course(course_id:int,course:CourseCreate,db:Session =Depends(get_db),current_user :User =Depends(get_current_user)):
    existing_course =db.query(Course).filter(Course.id ==course_id).first()

    if not existing_course:
        raise HTTPException(status_code=404,detail="course not found")

    existing_course.title =course.title
    existing_course.description =course.description
    existing_course.instructor =course.instructor
    existing_course.price=course.price

    db.commit()
    db.refresh(existing_course)

    return{
        "message ":"Course updated successfully",
        "course":existing_course
    }

@app.delete("/courses/{course_id}")
def delete_course(course_id :int,db:Session =Depends(get_db),current_user :User =Depends(get_current_user)):
    existing_course= db.query(Course).filter(Course.id ==course_id).first()
    if not existing_course:
        raise HTTPException(status_code=404,detail="course not found")
    db.delete(existing_course)
    db.commit()
    return{
        "message":"course deleted successfully"
    }