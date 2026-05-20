from sqlalchemy.orm import Session 
from app.models.code_file import CodeFile 
from app.models.project import Project 




def create_file(db:Session,project_id:int,payload,current_user):
      
    project = db.query(Project).filter(
            Project.user_id == current_user['id'],
            Project.id == project_id
      ).first() 

    if not project:
            return None 

    file = CodeFile(filename=payload.filename,language=payload.language,content=payload.content,project_id=project.id)       
    db.add(file)
    db.commit() 
    db.refresh(file)
    return file 




def get_project_files(db:Session, project_id, current_user):
      
      project = db.query(Project).filter(Project.id==project_id,Project.user_id==current_user['id'])
      if not project:
            return None 

      files = db.query(CodeFile).filter(CodeFile.project_id==project_id).all() 
      return files 
      
      


def get_single_files(db:Session,file_id:int,current_user):
   
    
      files = db.query(CodeFile).join(Project).filter(
        CodeFile.id == file_id ,
        Project.user_id == current_user['id'],
      ).first() 
      return files 



def delete_file(db: Session, file_id: int, current_user):
    file = db.query(CodeFile).join(Project).filter(
        CodeFile.id == file_id,
        Project.user_id == current_user["id"]
    ).first()

    if file:
        db.delete(file)
        db.commit()

    return file
