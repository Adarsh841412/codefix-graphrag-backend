from fastapi import APIRouter 

router = APIRouter(prefix="/projects",tags=['projects']) 

@router.post("/")
def create_project():
    return {
        "messages":"create project route working"
    }



@router.get("/")
def get_project():
    return {
        "messages":"get project route working"
    }
