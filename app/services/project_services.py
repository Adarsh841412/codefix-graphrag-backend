from sqlalchemy.orm import Session 
from app.models.project import Project


def create_project(db:Session,payload,current_user):
    
    project = Project(name=payload.name,description=payload.description,user_id=current_user["id"])
    db.add(project)
    db.commit() 
    db.refresh(project) 
    return project 
   

def get_all_projects(db:Session,current_user):

    return db.query(Project).filter(Project.user_id==current_user['id']).all()


def get_one_project(project_id,db,current_user):
    return db.query(Project).filter(Project.id==project_id,Project.user_id==current_user['id']).first()
   


def delete_project(db, project_id, current_user):

    project = db.query(Project).filter(Project.id==project_id,Project.user_id==current_user['id']).first()
    if project:
        db.delete(project)
        db.commit() 
    return project     
   