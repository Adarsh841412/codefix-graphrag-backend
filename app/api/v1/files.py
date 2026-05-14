from fastapi import APIRouter

router = APIRouter(prefix="/files", tags=["Files"])


@router.post("/upload")
def upload_file():
    return {
        "message": "Upload file route working"
    }


@router.get("/")
def get_files():
    return {
        "message": "Get files route working"
    }