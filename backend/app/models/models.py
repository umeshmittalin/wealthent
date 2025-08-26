from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Numeric
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    full_name = Column(String)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)  # e.g., 'Advisor','Compliance','Supervisor','Ops','Client'

class UserRole(Base):
    __tablename__ = "user_roles"
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    role_id = Column(Integer, ForeignKey("roles.id"), primary_key=True)

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True)
    code = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    pan = Column(String)
    kyc_status = Column(String)  # Pending/Verified
    risk_label = Column(String)  # Conservative/Balanced/Aggressive
    created_at = Column(DateTime, default=datetime.utcnow)

class RiskAssessment(Base):
    __tablename__ = "risk_assessments"
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("clients.id"))
    score = Column(Integer)
    label = Column(String)
    details = Column(Text)  # JSON string of Q&A
    created_at = Column(DateTime, default=datetime.utcnow)

class Goal(Base):
    __tablename__ = "goals"
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("clients.id"))
    name = Column(String)
    target_amount = Column(Numeric)
    years_to_goal = Column(Integer)

class Recommendation(Base):
    __tablename__ = "recommendations"
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("clients.id"))
    status = Column(String, default="draft")  # draft/review/approved/published
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class RecommendationItem(Base):
    __tablename__ = "recommendation_items"
    id = Column(Integer, primary_key=True)
    recommendation_id = Column(Integer, ForeignKey("recommendations.id"))
    asset_class = Column(String)  # Equity (India)/Equity (International)/Debt/Gold
    weight = Column(Numeric)  # 0..1
    
class AuditEvent(Base):
    __tablename__ = "audit_events"
    id = Column(Integer, primary_key=True)
    actor_user_id = Column(Integer, ForeignKey("users.id"))
    action = Column(String)          # e.g., 'CREATE_RECO','APPROVE','LOGIN'
    entity = Column(String)          # 'client','recommendation','document'...
    entity_id = Column(Integer)      # nullable for global events
    ts = Column(DateTime, default=datetime.utcnow)
    meta = Column(Text)              # JSON string (request hash, IP, etc.)
