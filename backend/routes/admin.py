from models.model import *
from flask import request

from . import *


class PendingCompanies(Resource):
    
    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):
        
        user_id, role = get_jwt_identity(), get_jwt()['role']

        user = User.query.filter_by(id=user_id, role=role).first()

        if user:            

            Companies = Company.query.filter_by(approval_status='pending').all()

        
            return { 'Companies': [company.to_dict() for company in Companies] }, 200

        else:

            return {'msg':'User doesnot exists'}, 401



class ApprovedCompanies(Resource):

    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']



        user = User.query.filter_by(id=user_id, role=role).first()

        if user:

            Companies = Company.query.filter_by(approval_status='approved').all()


            return { 'Companies': [company.to_dict() for company in Companies] }, 200

        else:

            return {'msg':'User doesnot exists'}, 401




class AllCompanies(Resource):

    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        user = User.query.filter_by(id=user_id, role=role).first()

        if user:

            Companies = Company.query.all()


            return { 'Companies': [company.to_dict() for company in Companies] }, 200

        else:

            return {'msg':'User doesnot exists'}, 401



class ApproveCompany(Resource):

    @jwt_required()
    def post(self):
        
        data = request.get_json()
        user_id, role, company_id, company_type = get_jwt_identity(), get_jwt()['role'], data.get('company_id'), data.get('company_type') 
        
        print(f'company_id: {company_id}\n company_type: {company_type}')
        print(request.form)

        if role != 'admin':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401

        else:

            company = Company.query.filter_by(id=company_id).first()

            company.approval_status = 'approved'

            db.session.commit()

            cache.clear()

            if company_type == 'all':
                companies = Company.query.all()
                return {'Companies': [company.to_dict() for company in companies]}, 200
            else:
                companies = Company.query.filter_by(approval_status=company_type).all()
                return {'Companies': [company.to_dict() for company in companies]}, 200



class RejectCompany(Resource):

    @jwt_required()
    @cache.cached(timeout=300)
    def post(self):
        

        data = request.get_json()
        user_id, role, company_id, company_type = get_jwt_identity(), get_jwt()['role'], data.get('company_id'), data.get('company_type')

        if role != 'admin':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401

        else:

            company = Company.query.filter_by(id=company_id).first()

            company.approval_status = 'rejected'

            db.session.commit()

            cache.clear()

            if company_type == 'all':
                companies = Company.query.all()
                return {'Companies': [company.to_dict() for company in companies]}, 200
            else:
                companies = Company.query.filter_by(approval_status=company_type).all()
                return {'Companies': [company.to_dict() for company in companies]}, 200


class SearchCompany(Resource):

    @jwt_required()
    def post(self):


        data = request.get_json()
        user_id, role, company_name, description, location = get_jwt_identity(), get_jwt()['role'], data.get('company_name'), data.get('description'), data.get('location')

        if role != 'admin':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401

        
        filters = []

        if company_name:
            filters.append(Company.company_name.ilike(f"%{company_name}%"))

        if description:
            filters.append(Company.description.ilike(f"%{description}%"))

        if location:
            filters.append(Company.location.ilike(f"%{location}%"))

        query = Company.query

        if filters:
            query = query.filter(or_(*filters))

        companies = query.all()
        cache.clear()
        print(companies[0].company_name)

        return {'Companies': [company.to_dict() for company in companies]}, 200






class PendingJobs(Resource):
    
    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'admin':
            return {'msg':'Invalid role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if user:

            Jobs = JobPosition.query.filter_by(approval_status='pending').all()


            return { 'Jobs': [job.to_dict() for job in Jobs] }, 200

        else:

            return {'msg':'User doesnot exists'}, 401
    

class ApprovedJobs(Resource):
    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'admin':
            return {'msg':'Invalid role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if user:

            Jobs = JobPosition.query.filter_by(approval_status='approved').all()


            return { 'Jobs': [job.to_dict() for job in Jobs] }, 200

        else:

            return {'msg':'User doesnot exists'}, 401

class AllJobs(Resource):
    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'admin':
            return {'msg':'Invalid role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if user:

            Jobs = JobPosition.query.all()


            return { 'Jobs': [job.to_dict() for job in Jobs] }, 200

        else:

            return {'msg':'User doesnot exists'}, 401

class ApproveJob(Resource):
    
    @jwt_required()
    def post(self):


        data = request.get_json()
        user_id, role, job_id, job_type = get_jwt_identity(), get_jwt()['role'], data.get('job_id'), data.get('job_type')

        if role != 'admin':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401

        else:

            job = JobPosition.query.filter_by(id=job_id).first()

            job.approval_status = 'approved'

            db.session.commit()
            
            cache.clear()

            if job_type == 'all':
                Jobs = JobPosition.query.all()
                return {'Jobs': [job.to_dict() for job in Jobs]}, 200
            else:
                Jobs = JobPosition.query.filter_by(approval_status=job_type).all()
                return {'Jobs': [job.to_dict() for job in Jobs]}, 200

class RejectJob(Resource):
    @jwt_required()
    def post(self):


        data = request.get_json()
        user_id, role, job_id, job_type = get_jwt_identity(), get_jwt()['role'], data.get('job_id'), data.get('job_type')

        if role != 'admin':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401

        else:

            job = JobPosition.query.filter_by(id=job_id).first()

            job.approval_status = 'rejected'

            db.session.commit()
            
            cache.clear()

            if job_type == 'all':
                Jobs = JobPosition.query.all()
                return {'Jobs': [job.to_dict() for job in Jobs]}, 200
            else:
                Jobs = JobPosition.query.filter_by(approval_status=job_type).all()
                return {'Jobs': [job.to_dict() for job in Jobs]}, 200









class Students(Resource):
    @jwt_required()
    @cache.cached(timeout=300)
    def get(self):

        user_id, role = get_jwt_identity(), get_jwt()['role']

        if role != 'admin':
            return {'msg':'Invalid role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if user:

            Students = Student.query.all()


            return { 'Students': [student.to_dict() for student in Students] }, 200

        else:

            return {'msg':'User doesnot exists'}, 401
    


class UpdateStudent(Resource):

    @jwt_required()
    def post(self):


        data = request.get_json()
        user_id, role, student_id, new_status = get_jwt_identity(), get_jwt()['role'], data.get('student_id'), data.get('new_status')

        if role != 'admin':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401

        else:

            student = Student.query.filter_by(id=student_id).first()

            if new_status == 'approved':
                student.user.is_blacklisted = False
            elif new_status == 'blacklisted':
                student.user.is_blacklisted = True


            db.session.commit()

            cache.clear()

            Students = Student.query.all()
            return {'Students': [student.to_dict() for student in Students]}, 200



class SearchStudent(Resource):

    @jwt_required()
    def post(self):


        data = request.get_json()
        user_id, role, name, roll, contact = get_jwt_identity(), get_jwt()['role'], data.get('name'), data.get('roll'), data.get('contact')

        if role != 'admin':
            return {'msg': 'Invalid Role'}, 401

        user = User.query.filter_by(id=user_id, role=role).first()

        if not user:
            return {'msg': 'User doesnot exists'}, 401


        filters = []

        if name:
            filters.append(Student.name.ilike(f"%{name}%"))

        if roll:
            filters.append(Student.roll.ilike(f"%{roll}%"))

        if contact:
            filters.append(Student.contact.ilike(f"%{contact}%"))

        query = Student.query

        if filters:
            query = query.filter(or_(*filters))

        students = query.all()


        return {'Students': [student.to_dict() for student in students]}, 200
