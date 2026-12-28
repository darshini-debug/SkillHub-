from fastapi import FastAPI
import httpx
from fastapi import Request, Response
from pydantic import BaseModel
from pydantic import BaseModel
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends
from fastapi.middleware.cors import CORSMiddleware
import os

class LoginRequest(BaseModel):
    email: str
    password: str


app = FastAPI(title="SkillHub API Gateway")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://skill-hub-ochre.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
security = HTTPBearer()


AUTH_SERVICE_URL = os.getenv(
    "AUTH_SERVICE_URL",
    "http://127.0.0.1:8001"
)

COURSE_SERVICE_URL = os.getenv(
    "COURSE_SERVICE_URL",
    "http://127.0.0.1:8002"
)
@app.get("/")
def gateway_home():
    return {"message": "Welcome to SkillHub API Gateway"}
@app.post("/register")
async def register(request: Request):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{AUTH_SERVICE_URL}/auth/register",
            content=await request.body(),
            headers={"content-type": request.headers.get("content-type", "application/json")}
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type")
    )

@app.post("/login")
async def login(data: LoginRequest):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{AUTH_SERVICE_URL}/auth/login",
            json=data.model_dump()
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type")
    )
class CourseCreate(BaseModel):
    title: str
    description: str
    instructor: str
    price: float
@app.get("/courses")
async def get_courses():
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{COURSE_SERVICE_URL}/courses"
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type")
    )

@app.get("/courses/{course_id}")
async def get_course(course_id: int):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{COURSE_SERVICE_URL}/courses/{course_id}"
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type")
    )

@app.post("/courses")
async def create_course(
    course: CourseCreate,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{COURSE_SERVICE_URL}/courses",
            json=course.model_dump(),
            headers={
                "Authorization": f"Bearer {credentials.credentials}"
            }
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type")
    )
@app.put("/courses/{course_id}")
async def update_course(
    course_id: int,
    course: CourseCreate,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    async with httpx.AsyncClient() as client:
        response = await client.put(
            f"{COURSE_SERVICE_URL}/courses/{course_id}",
            json=course.model_dump(),
            headers={
                "Authorization": f"Bearer {credentials.credentials}"
            }
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type")
    )
@app.delete("/courses/{course_id}")
async def delete_course(
    course_id: int,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    async with httpx.AsyncClient() as client:
        response = await client.delete(
            f"{COURSE_SERVICE_URL}/courses/{course_id}",
            headers={
                "Authorization": f"Bearer {credentials.credentials}"
            }
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get("content-type")
    )