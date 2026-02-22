from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import List, Optional

class ProjectMetadataBase(BaseModel):
    key: str
    value: str

class ProjectMetadataCreate(ProjectMetadataBase):
    pass

class ProjectMetadata(ProjectMetadataBase):
    id: UUID
    project_id: UUID
    model_config = ConfigDict(from_attributes=True)

class ProjectBase(BaseModel):
    title: str
    type: str # ML, EDA, PowerBI, ETL
    github_link: Optional[str] = None
    problem_statement: Optional[str] = None
    is_runnable: bool = False
    is_public: bool = True

class ProjectCreate(ProjectBase):
    metadata_entries: Optional[List[ProjectMetadataCreate]] = []

class Project(ProjectBase):
    id: UUID
    created_at: datetime
    metadata_entries: List[ProjectMetadata] = []
    model_config = ConfigDict(from_attributes=True)

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: UUID
    role: str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
