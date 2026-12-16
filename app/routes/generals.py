from fastapi import APIRouter

router = APIRouter(
    tags=['General Endpoints']
)


@router.get("/health")
def health():
    return {"status":"200 Ok"}

@router.get("/")
def base():
    return {"message":"welcome to the app"}