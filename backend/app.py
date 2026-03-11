from flask import Flask
from flask_restful import  Api
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, get_jwt
from flask_jwt_extended import JWTManager

from flask_cors import CORS

from werkzeug.security import generate_password_hash, check_password_hash

from models.model import *

from routes.login import Login
from routes.register import StudentRegister
from routes.register import CompanyRegister
from routes.dashboard import Dashboard

from routes.admin import *
from routes.company import *
from routes.student import *

from datetime import timedelta

app = Flask(__name__)

CORS(
    app,
    resources={r"/*": {"origins": "*"}},
    allow_headers=["Content-Type", "Authorization"],
)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placement.db'
app.config['JWT_SECRET_KEY'] = 'I have built this project myself after painful debugging'
app.config["JWT_COOKIE_CSRF_PROTECT"] = False
app.config["JWT_TOKEN_LOCATION"] = ["headers"]
app.secret_key = 'nitil poddari'
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(days=1)



app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_HOST'] = 'localhost'
app.config['CACHE_REDIS_PORT'] = 6379
app.config['CACHE_REDIS_DB'] = 0
app.config['CACHE_DEFAULT_TIMEOUT'] = 300



app.config['MAIL_SERVER']='sandbox.smtp.mailtrap.io'
app.config['MAIL_PORT'] = 2525
app.config['MAIL_USERNAME'] = '9f0fa16474bc81'
app.config['MAIL_PASSWORD'] = 'a7b19e41f036ba'
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False



cache.init_app(app) 



db.init_app(app)

jwt = JWTManager(app)

@jwt.invalid_token_loader
def invalid_token_callback(error):
    print("INVALID TOKEN:", error)
    return {"msg": "Invalid token", "error": error}, 422

@jwt.unauthorized_loader
def missing_token_callback(error):
    print("MISSING TOKEN:", error)
    return {"msg": "Missing token", "error": error}, 401


@jwt.expired_token_loader
def my_expired_token_callback(jwt_header, jwt_payload):
    return jsonify({
        'msg': 'The token has expired.'
    }), 401

with app.app_context():

    db.create_all()

    check_admin = User.query.filter_by(email='admin@gmail.com', role='admin').first()

    if not check_admin:
        user = User(email='admin@gmail.com', password_hash=generate_password_hash('1234'), role='admin')
        db.session.add(user)
        db.session.commit()
        print('🟥🟧🟨🟩🟦🟪🟪 This is the first run of the app and admin has been created programatically 🟥🟧🟨🟩🟦🟪🟪')



api = Api(app)


api.add_resource(Login, '/login')
api.add_resource(StudentRegister, '/student/register')
api.add_resource(CompanyRegister, '/company/register')
api.add_resource(Dashboard, '/dashboard')


#Admin endpoints
api.add_resource(PendingCompanies, '/admin/pending-companies')
api.add_resource(ApprovedCompanies, '/admin/approved-companies')
api.add_resource(AllCompanies, '/admin/all-companies')
api.add_resource(ApproveCompany, '/admin/approve-company')
api.add_resource(RejectCompany, '/admin/reject-company')

api.add_resource(PendingJobs, '/admin/pending-jobs')
api.add_resource(ApprovedJobs, '/admin/approved-jobs')
api.add_resource(AllJobs, '/admin/all-jobs')
api.add_resource(ApproveJob, '/admin/approve-job')
api.add_resource(RejectJob, '/admin/reject-job')
api.add_resource(SearchCompany, '/admin/search-company')
api.add_resource(Students, '/admin/students')
api.add_resource(UpdateStudent, '/admin/update-student')
api.add_resource(SearchStudent, '/admin/search-student')




#Company endpoints
api.add_resource(CompanyDashboard, '/company')
api.add_resource(CompanyCreateJob, '/company/create-job')
api.add_resource(CompanyUpdateJobStatus, '/company/update-status')
api.add_resource(CompanyJobDetail, '/company/job-detail/<int:job_id>')
api.add_resource(RejectApplication, '/company/reject-application')
api.add_resource(SelectApplication, '/company/select-application')
api.add_resource(ShortlistApplication, '/company/shortlist-application')





#Studemt Endpoint
api.add_resource(StudentDashboard, '/student')
api.add_resource(StudentApply, '/student/apply')
api.add_resource(StudentSearchJob, '/student/search')
