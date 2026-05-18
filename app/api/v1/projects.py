from fastapi import APIRouter,Depends,Body
from app.schemas.project import ProjectCreate,ProjectResponse 
from sqlalchemy.orm import Session 
from app.db.postgres import get_db
router = APIRouter(prefix="/projects",tags=['projects']) 
from typing import Annotated 
from datetime import datetime
from app.core.security import get_current_user
from app.services.project_services import create_project,get_all_projects,get_one_project,delete_project

@router.post("/",response_model=ProjectResponse)
def create_new_project(payload:Annotated[ProjectCreate,Body(...)],db:Session=Depends(get_db),current_user=Depends(get_current_user)):
       
       return create_project(db,payload,current_user)
       
     
@router.get("/",response_model=list[ProjectResponse])
def list_projects(db:Session = Depends(get_db),current_user=Depends(get_current_user)):
       return get_all_projects(db,current_user)



@router.get("/{project_id}",response_model=ProjectResponse)
def single_project(project_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
       return get_one_project(project_id,db,current_user)




@router.delete("/{project_id}")
def remove_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return delete_project(db, project_id, current_user)


