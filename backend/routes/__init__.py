from flask import request
from flask import jsonify
from flask_restful import Resource
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, get_jwt
from flask_jwt_extended import JWTManager

from sqlalchemy import or_ , desc

from werkzeug.security import generate_password_hash, check_password_hash
