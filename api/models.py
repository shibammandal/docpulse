from sqlalchemy import Boolean, Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
import datetime

from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    github_id = Column(String, unique=True, index=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    installations = relationship("Installation", back_populates="user")

class Installation(Base):
    """Represents a GitHub App Installation"""
    __tablename__ = "installations"

    id = Column(Integer, primary_key=True, index=True) # The GitHub installation ID
    user_id = Column(Integer, ForeignKey("users.id"))
    target_type = Column(String) # User or Organization
    target_name = Column(String) # Username or Org name
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="installations")
    repositories = relationship("Repository", back_populates="installation")

class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True) # GitHub repository ID
    installation_id = Column(Integer, ForeignKey("installations.id"))
    full_name = Column(String, unique=True, index=True)
    is_active = Column(Boolean, default=True)
    generate_architecture = Column(Boolean, default=True)
    generate_onboarding = Column(Boolean, default=False)
    last_sync = Column(DateTime, nullable=True)

    installation = relationship("Installation", back_populates="repositories")
