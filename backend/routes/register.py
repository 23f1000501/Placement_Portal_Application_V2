from routes import *
from models.model import *

class CompanyRegister(Resource):

    def post(self):

        data = request.json

        email = data.get('email')
        password = data.get('password')

        user = User.query.filter_by(email=email).first()

        if user:

            return { "message": "Email already in use" }, 400

        password_hash = generate_password_hash(password)
        user = User(email=email, password_hash=password_hash, role='company')

        db.session.add(user)
        db.session.flush()


        description = data.get('description')
        company_name = data.get('companyName')
        location = data.get('location')
        website = data.get('website')
        hr_contact = data.get('hrContact')
        hr_name = data.get('hrName')
        
        company = Company(user_id=user.id, company_name=company_name, description=description, location=location, website=website, hr_name=hr_name, hr_contact=hr_contact)

        db.session.add(company)
        db.session.commit()

        return {"message": "Company successfully registered!\n Kindly wait for Admin Approval!!"}, 201














class StudentRegister(Resource):

    def post(self):

        data = request.json

        email = data.get('email')
        password = data.get('password')

        user = User.query.filter_by(email=email).first()

        if user:

            return { "message": "Email already in use" }, 400
        
        password_hash = generate_password_hash(password)
        user = User(email=email, password_hash=password_hash, role='student')

        db.session.add(user)
        db.session.flush()
        
        
        roll = data.get('roll')
        name = data.get('name')
        branch = data.get('branch')
        year = data.get('year')
        contact = data.get('contact')
        resume_link = data.get('resumeLink')

        student = Student(user_id=user.id, roll=roll, name=name, branch=branch, year=year, contact=contact, resume_link=resume_link)

        db.session.add(student)
        db.session.commit()

        return {"message": "Student successfully registered!"}, 201
    

