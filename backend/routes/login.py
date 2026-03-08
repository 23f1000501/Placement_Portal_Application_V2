from . import *
from models.model import * 


class Login(Resource):
    
    def post(self):       
      
        data = request.get_json()
        email = data.get('email')
        #email = 'admin@gmail.com'
        password = data.get('password')
        
        if not email or not password:
            return {'msg': 'invalid email or password!'}, 400


        #print("Headers:", request.headers)
        #print("Raw data:", request.data)
        #print("JSON:", request.json)

        user = User.query.filter_by(email=email).first()
        
        if user:


            if user.role == 'company':
                company = Company.query.filter_by(user_id=user.id).first()

                if company.approval_status == 'pending':
                    return {'msg': 'pending admin approval'}, 400
                elif company.approval_status in ['blacklisted','reject']:
                    return {'msg': 'Company not allowed'}, 400
               
            
            if check_password_hash(user.password_hash, password):

                token = create_access_token(
                        identity= str(user.id),
                        additional_claims = {
                            "role": user.role,
                            })
                
                return {'token': token}, 200

            else:                
                return {"msg":"Invalid Credentials"}, 401
        
        else:         
            return {"msg":"User doesnot exists"}, 401






