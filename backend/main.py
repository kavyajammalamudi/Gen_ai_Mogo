from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi import Depends
from login import router as login_router
from resume_analyser import router as resume_router  

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(login_router, prefix="/auth", tags=["auth"])

# Include resume analyzer routes
app.include_router(resume_router, prefix="/resume", tags=["resume"])  # <-- add this

# # Data Models (Request Schemas)
# # ------------------------------
# class LoginRequest(BaseModel):
#     username: str   # lowercase for consistency
#     password: str

# class CreateTask(BaseModel): 
#     title: str
#     description: str

# # ------------------------------
# # Routes
# # ------------------------------
# @app.get("/")
# async def read_root():
#     return {"message": "Welcome to the Resume Analyzer API"}

# @app.post("/login")
# async def login(request: LoginRequest):
#     # You can access request.username and request.password here
#     return {"message": "Login successful", "user": request.username}

# @app.post("/create_task")
# async def create_task(task: CreateTask):
#     return {"message": "Task created successfully", "task": task}
