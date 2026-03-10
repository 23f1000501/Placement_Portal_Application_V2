from models.model import *
from flask import request

from . import *


class PendingCompanies(Resource):
    
    @jwt_required()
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

            if company_type == 'all':
                companies = Company.query.all()
                return {'Companies': [company.to_dict() for company in companies]}, 200
            else:
                companies = Company.query.filter_by(approval_status=company_type).all()
                return {'Companies': [company.to_dict() for company in companies]}, 200



class RejectCompany(Resource):

    @jwt_required()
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

            if company_type == 'all':
                companies = Company.query.all()
                return {'Companies': [company.to_dict() for company in companies]}, 200
            else:
                companies = Company.query.filter_by(approval_status=company_type).all()
                return {'Companies': [company.to_dict() for company in companies]}, 200

