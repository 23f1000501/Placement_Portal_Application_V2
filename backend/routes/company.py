from models.model import *
from datetime import datetime
from flask import request

from . import *

class CompanyDashboard(Resource):

    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']
        
        if role != 'company':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            company = Company.query.filter_by(user_id=user_id).first()

            Jobs = JobPosition.query.filter_by(company_id=company.id).order_by(desc(JobPosition.created_at)).all()
            Applications = Application.query.join(JobPosition).join(Company).filter(Company.id == user_id).all()
            Shortlisted = Application.query.join(JobPosition).join(Company).filter(Company.id == user_id, Application.status == 'shortlisted' ).all()

            return { 'Jobs': [job.to_dict() for job in Jobs],
                    'Applications': [application.to_dict() for application in Applications],
                    'Shortlisted': [application.to_dict() for application in Shortlisted],
                    }, 200

        else:

            return {'msg':'User is invalid!!'}, 401

class CompanyCreateJob(Resource):
    
    @jwt_required()
    def post(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'company':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            
            company = Company.query.filter_by(user_id=user_id).first()

            data = request.get_json()
            title = data['title']
            description = data['description']
            eligibility = data['eligibility']
            deadline = data['deadline']

            new_job = JobPosition(company_id=company.id, title=title, description=description, eligibility=eligibility, deadline=datetime.strptime(deadline, '%Y-%m-%dT%H:%M'))

            db.session.add(new_job)
            db.session.commit()
            
            cache.clear()
            Jobs = JobPosition.query.filter_by(company_id=company.id).order_by(desc(JobPosition.created_at)).all()


            return { 'Jobs': [job.to_dict() for job in Jobs] }, 200

        else:

            return {'msg':'User is invalid!!'}, 401



class CompanyUpdateJobStatus(Resource):

    @jwt_required()
    def post(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'company':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            job_id = request.get_json()['job_id']
            print("🟥🟧🟨🟩🟦🟪🟪job is provided is ", job_id)
        
            job = JobPosition.query.filter_by(id=job_id).first()

            job.status = 'active' if job.status == 'closed' else 'closed'

            db.session.commit()

            cache.clear()
            
            company = Company.query.filter_by(user_id=user.id).first()
            Jobs = JobPosition.query.filter_by(company_id=company.id).order_by(desc(JobPosition.created_at)).all()

            return { 'Jobs': [job.to_dict() for job in Jobs],
                    }, 200

        else:

            return {'msg':'User is invalid!!'}, 401



class CompanyJobDetail(Resource):

    @jwt_required()
    @cache.cached(timeout=300)
    def get(self, job_id):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'company':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            company = Company.query.filter_by(user_id=user_id).first()
            Applications = Application.query.filter_by(job_position_id=job_id, status='applied').all()
            Shortlisted = Application.query.filter_by(job_position_id=job_id, status='shortlisted').all()
            Selected = Application.query.filter_by(job_position_id=job_id, status='selected').all()

            return { 
                    'Applications': [application.to_dict() for application in Applications],
                    'Shortlisted': [application.to_dict() for application in Shortlisted],
                    'Selected': [application.to_dict() for application in Selected],
                    }, 200

        else:
            return {'msg':'User is invalid!!'}, 401




class RejectApplication(Resource):

    @jwt_required()
    def post(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'company':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            application_id = request.get_json()['application_id']
            feedback = request.get_json()['feedback']

            application = Application.query.filter_by(id=application_id).first()
            job_id = application.job_position_id

            application.status = 'rejected'
            application.feedback = feedback

            db.session.commit()

            cache.clear()
            
            Applications = Application.query.filter_by(job_position_id=job_id, status='applied').all()
            Shortlisted = Application.query.filter_by(job_position_id=job_id, status='shortlisted').all()
            Selected = Application.query.filter_by(job_position_id=job_id, status='selected').all()

            return {
                    'Applications': [application.to_dict() for application in Applications],
                    'Shortlisted': [application.to_dict() for application in Shortlisted],
                    'Selected': [application.to_dict() for application in Selected],
                    }, 200

        else:
            return {'msg':'User is invalid!!'}, 401



class SelectApplication(Resource):

    @jwt_required()
    def post(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'company':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            application_id = request.get_json()['application_id']

            application = Application.query.filter_by(id=application_id).first()
            job_id = application.job_position_id

            application.status = 'selected'

            db.session.commit()

            cache.clear()

            Applications = Application.query.filter_by(job_position_id=job_id, status='applied').all()
            Shortlisted = Application.query.filter_by(job_position_id=job_id, status='shortlisted').all()
            Selected = Application.query.filter_by(job_position_id=job_id, status='selected').all()

            return {
                    'Applications': [application.to_dict() for application in Applications],
                    'Shortlisted': [application.to_dict() for application in Shortlisted],
                    'Selected': [application.to_dict() for application in Selected],
                    }, 200

        else:
            return {'msg':'User is invalid!!'}, 401



class ShortlistApplication(Resource):

    @jwt_required()
    def post(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'company':
            return {'msg': 'Invalid role'}, 401

        user = User.query.filter_by(id=user_id).first()

        if user:
            application_id = request.get_json()['application_id']
            interview_schedule = request.get_json()['interview_schedule']
            feedback = request.get_json()['feedback']


            

            application = Application.query.filter_by(id=application_id).first()
            job_id = application.job_position_id

            application.status = 'shortlisted'
            application.feedback = feedback
            application.interview_schedule = datetime.strptime(interview_schedule, '%Y-%m-%dT%H:%M')

            db.session.commit()

            cache.clear()
            
            print(application.to_dict())

            Applications = Application.query.filter_by(job_position_id=job_id, status='applied').all()
            Shortlisted = Application.query.filter_by(job_position_id=job_id, status='shortlisted').all()
            Selected = Application.query.filter_by(job_position_id=job_id, status='selected').all()

            return {
                    'Applications': [application.to_dict() for application in Applications],
                    'Shortlisted': [application.to_dict() for application in Shortlisted],
                    'Selected': [application.to_dict() for application in Selected],
                    }, 200

        else:
            return {'msg':'User is invalid!!'}, 401
