from routes import *
from models.model import db, User, Student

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
    

