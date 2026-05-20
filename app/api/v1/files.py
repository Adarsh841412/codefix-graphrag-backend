from fastapi import APIRouter,Depends 
from app.schemas.file import FileCreate,FileResponse 
from app.db.postgres import get_db 
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.services.file_service import create_file ,get_project_files , get_single_files , delete_file

router = APIRouter(prefix="/files",tags=['Files'])





@router.post("/{project_id}",response_model=FileResponse)
def upload_file(project_id:int,payload:FileCreate,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    
    return create_file(db,project_id,payload,current_user)



@router.get("/{project_id}/",response_model=list[FileResponse])
def all_files(project_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
     return get_project_files(db, project_id, current_user)





@router.get("/single/{file_id}", response_model=FileResponse)
def single_file(
    file_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_single_files(db, file_id, current_user)



@router.delete("/{file_id}")
def remove_file(
    file_id:int ,
    db:Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return delete_file(db, file_id, current_user)








