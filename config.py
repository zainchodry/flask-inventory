import os




class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///inventory.db"
    SQLALCHEMT_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.path.join('SECRET_KEY') or 'my-secret-key'



