from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String, Integer, DateTime, UniqueConstraint


from flask_caching import Cache

from datetime import datetime

class Base(DeclarativeBase):
    pass

cache = Cache()
mail = Mail()
db = SQLAlchemy(model_class=Base)

from zoneinfo import ZoneInfo
def india_time():
    return datetime.now(ZoneInfo("Asia/Kolkata"))



class User(db.Model):

    __tablename__ = 'user'

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email:Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password_hash:Mapped[str] = mapped_column(String(255), nullable=False)
    role:Mapped[str] = mapped_column(nullable=False)
    is_active:Mapped[bool] = mapped_column(default=True)
    is_blacklisted:Mapped[bool] = mapped_column(default=False)

    created_at:Mapped[datetime] = mapped_column(DateTime, default=india_time)

    student = relationship('Student', back_populates='user', cascade='all, delete-orphan', uselist=False)
    company = relationship('Company', back_populates='user', cascade='all, delete-orphan', uselist=False)

    def te_dict(self):
        return {
                "id": self.id,
                "email": self.email,
                "passwordHash": self.password_hash,
                "role": self.role,
                "isActive": self.is_active,
                "isBlacklisted": self.is_blacklisted,
                }




class Student(db.Model):

    __tablename__ = 'student'

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id:Mapped[int] = mapped_column(ForeignKey('user.id'), unique=True, nullable=False)
    roll:Mapped[str] = mapped_column(unique=True, nullable=False)
    name:Mapped[str] =  mapped_column(String(200), nullable=False)
    branch:Mapped[str] =  mapped_column(nullable=False)
    year:Mapped[str] =  mapped_column(nullable=False)
    contact:Mapped[str] =  mapped_column(unique=True, nullable=False)
    resume_link:Mapped[str] = mapped_column(nullable=False)

    
    user = relationship('User', back_populates='student')
    applications = relationship('Application', back_populates='student', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
                'id': self.id,
                'userId': self.user_id,
                'roll': self.roll,
                'name': self.name,
                'branch': self.branch,
                'year': self.year,
                'contact': self.contact,
                'resumeLink': self.resume_link,
                'isBlacklisted': self.user.is_blacklisted
                }


class Company(db.Model):

    __tablename__ = 'company'

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id:Mapped[int] = mapped_column(ForeignKey('user.id'), unique=True, nullable=False)
    company_name:Mapped[str] = mapped_column(nullable=False, unique=True)
    description:Mapped[str] = mapped_column(nullable=False)
    location:Mapped[str] = mapped_column(nullable=False)
    website:Mapped[str] = mapped_column(nullable=False)
    hr_name:Mapped[str] = mapped_column(nullable=False)
    hr_contact:Mapped[str] = mapped_column(nullable=False)
    approval_status:Mapped[str] = mapped_column(default='pending')
    created_at:Mapped[datetime] = mapped_column(DateTime, default=india_time)

    user = relationship('User', back_populates='company')
    job_positions = relationship('JobPosition', back_populates='company', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
                'id': self.id,
                'userId': self.user_id,
                'companyName': self.company_name,
                'description': self.description,
                'location': self.location,
                'website': self.website,
                'hrName': self.hr_name,
                'hrContact': self.hr_contact,
                'approvalStatus': self.approval_status,
                'createdAt': self.created_at.isoformat(),
                }

class JobPosition(db.Model):

    __tablename__ = 'job_position'

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    company_id:Mapped[int] = mapped_column(ForeignKey('company.id'), nullable=False)
    title:Mapped[str] = mapped_column(nullable=False)
    description:Mapped[str] = mapped_column(nullable=False)
    eligibility:Mapped[str] = mapped_column(nullable=False)
    deadline:Mapped[datetime] = mapped_column(DateTime, nullable=False)

    approval_status:Mapped[str] = mapped_column(default='pending')
    status:Mapped[str] = mapped_column(default='active')
    created_at:Mapped[datetime] = mapped_column(DateTime, default=india_time)

    company = relationship('Company', back_populates='job_positions')
    applications = relationship('Application', back_populates='job_position', cascade='all, delete-orphan')


    def to_dict(self):
        return {
                'id': self.id,
                'companyId': self.company_id,
                'title': self.title,
                'description': self.description,
                'eligibility': self.eligibility,
                'deadline': self.deadline.isoformat(),
                'approvalStatus': self.approval_status,
                'status': self.status,
                'createdAt': self.created_at.isoformat(),
                'companyName': self.company.company_name,
                'applicantCount': len(self.applications)
                }


class Application(db.Model):

    __tablename__ = 'application'

    __table_args__ = ( UniqueConstraint( 'student_id', 'job_position_id', name='unique_application'), )

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    student_id:Mapped[int] = mapped_column(ForeignKey('student.id'), nullable=False)
    job_position_id:Mapped[int] = mapped_column(ForeignKey('job_position.id'), nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime, default=india_time)
    status:Mapped[str] = mapped_column(default='applied')

    interview_schedule:Mapped[datetime] = mapped_column(DateTime, nullable=True)
    feedback:Mapped[str] = mapped_column(nullable=True)

    job_position = relationship('JobPosition', back_populates='applications')
    student = relationship('Student', back_populates='applications')
    
    def to_dict(self):
        return {
                'id': self.id,
                'studentId': self.student_id,
                'jobPositionId': self.job_position_id,
                'companyName': self.job_position.company.company_name,
                'jobTitle': self.job_position.title,
                'description': self.job_position.description,
                'eligibility': self.job_position.eligibility,
                'studentName': self.student.name,
                'studentRoll': self.student.roll,
                'studentBranch': self.student.branch,
                'studentYear': self.student.year,
                'resumeLink': self.student.resume_link,
                'createdAt': self.created_at.isoformat(),
                'status': self.status,
                'interview_schedule': self.interview_schedule.isoformat() if self.interview_schedule else 'No Data',
                'feedback': self.feedback if self.feedback else 'No Data'
                }



