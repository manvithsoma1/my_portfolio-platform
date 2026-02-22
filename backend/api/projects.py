from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from db.session import get_db
from models.project import Project, ProjectMetadata
from schemas.project import ProjectCreate, Project as ProjectSchema
from services.ai_service import ai_service
import uuid

router = APIRouter(prefix="/projects", tags=["projects"])

@router.post("/", response_model=ProjectSchema)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    db_project = Project(
        title=project.title,
        type=project.type,
        github_link=project.github_link,
        problem_statement=project.problem_statement,
        is_runnable=project.is_runnable,
        is_public=project.is_public
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    
    for meta in project.metadata_entries:
        db_meta = ProjectMetadata(project_id=db_project.id, key=meta.key, value=meta.value)
        db.add(db_meta)
    
    db.commit()
    db.refresh(db_project)
    
    # Trigger AI Indexing (Simplified for now)
    content = f"{project.title}\n{project.problem_statement}"
    ai_service.index_project(db_project.id, content, {"title": project.title, "type": project.type})
    
    return db_project

@router.get("/", response_model=list[ProjectSchema])
def get_projects(db: Session = Depends(get_db)):
    return db.query(Project).filter(Project.is_public == True).all()

@router.get("/{project_id}", response_model=ProjectSchema)
def get_project(project_id: uuid.UUID, db: Session = Depends(get_db)):
    db_project = db.query(Project).filter(Project.id == project_id).first()
    if not db_project:
        raise HTTPException(status_code=404, detail="Project not found")
    return db_project
