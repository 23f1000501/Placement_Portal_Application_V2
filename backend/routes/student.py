from models.model import *
from flask import request

from . import *




class StudentDashboard(Resource):

    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'student':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            
            student = Student.query.filter_by(user_id=user_id).first()

            Jobs = JobPosition.query.filter_by(approval_status='approved').all()


            return {"Jobs": [job.to_dict() for job in Jobs]}, 200

        else:

            return {'msg':'User is invalid!!'}, 401



class StudentApply(Resource):

    @jwt_required()
    def post(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'student':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            
            student = Student.query.filter_by(user_id=user.id).first()
            job_id = request.get_json()['job_id']
            
            application = Application.query.filter_by(student_id=student.id, job_position_id=job_id).first()

            if application:
                return {'yourApplication': application.to_dict()}, 200

            new_application = Application(student_id=student.id, job_position_id=job_id, status='applied')

            db.session.add(new_application)
            db.session.commit()

            cache.clear()

            app = Application.query.filter_by(student_id=student.id, job_position_id=job_id, status='applied').first()

            return {
                    'yourApplication': app.to_dict(),
                    }, 200

        else:
            return {'msg':'User is invalid!!'}, 401


class StudentSearchJob(Resource):

    @jwt_required()
    def post(self):


        data = request.get_json()
        user_id, role, company_name, title, description, eligibility  = get_jwt_identity(), get_jwt()['role'], data.get('company_name'), data.get('title'), data.get('description'), data.get('eligibility')

        if role != 'student':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401

        print(company_name, title, description, eligibility)


        filters = []

        query = db.session.query(JobPosition).join(Company, JobPosition.company_id == Company.id) \
                  .filter(JobPosition.approval_status == 'approved')

        if company_name:
            filters.append(Company.company_name.ilike(f"%{company_name}%"))
        
        if title:
            filters.append(JobPosition.title.ilike(f"%{title}%"))

        if description:
            filters.append(JobPosition.description.ilike(f"%{description}%"))

        if eligibility:
            filters.append(JobPosition.eligibility.ilike(f"%{eligibility}%"))

        if filters:
            query = query.filter(or_(*filters))

        Jobs = query.all()

        print(Jobs[0].to_dict())


        return {'Jobs': [job.to_dict() for job in Jobs]}, 200
