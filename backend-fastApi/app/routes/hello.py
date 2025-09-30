from fastapi import APIRouter
from app.models.hello import HelloRequest, HelloResponse
from app.service.hello import say_hello

router = APIRouter()

@router.post("/hello", response_model=HelloResponse)
async def hello(req: HelloRequest):
    message = say_hello(req.name)
    return HelloResponse(message=message)

@router.get("/")
async def hello_get():
    return{"message":" Helo abang ku "}