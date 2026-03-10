from routes import *

from models.model import *


class Dashboard(Resource):
    
    @jwt_required()
    def get(self):

        user_id = int(get_jwt_identity())
        claims = get_jwt()
        role = claims['role']
        current_user = User.query.filter_by(id=user_id).first()

        if role == 'admin':


            
            num_users = User.query.count()
            num_students = Student.query.count()
            num_companies = Company.query.count()
            num_job_positions = JobPosition.query.count()
            num_applicants = Application.query.count()

            response = {
                    'numUsers': num_users,
                    'numStudents': num_students,
                    'numCompanies': num_companies,
                    'numJobPositions': num_job_positions,
                    'numApplications': num_applicants
                    }

            return response, 200

        elif role == 'student':


            student = Student.query.filter_by(user_id=user_id).first()

            job_positions = JobPosition.query.filter_by(approval_status='approved', status='active').all()
            your_applications = Application.query.filter_by(student_id=student.id).all()

            response = {
                    'name': student.name,
                    'email': current_user.email,
                    'roll': student.roll,
                    'resumeLink': student.resume_link,
                    'jobPositions': [job.to_dict() for job in job_positions],
                    'yourApplications': [application.to_dict() for application in your_applications]
                    }

            return response, 200

        elif role == 'company':


            company = Company.query.filter_by(user_id=user_id).first()

            jobs = JobPosition.query.filter_by(company_id=company.id).all()

            response = {
                    'companyName': company.company_name,
                    'hrName': company.hr_name,
                    'hrContact': company.hr_contact,
                    'yourJobs': [job.to_dict() for job in jobs]
                    }

            return response, 200

        else:

            return {'msg': 'Invalid User, your IP has been logged for suspicious activity!'}, 400

