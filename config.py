class Config:
    DEBUG = False
    TESTING = False
    SECRET_KEY = 'your-secret-key'

class DevelopmentConfig(Config):
    DEBUG = True
    DATABASE_URI = 'sqlite:///dev.db'

class ProductionConfig(Config):
    DATABASE_URI = 'mysql://user@localhost/prod'

class TestingConfig(Config):
    TESTING = True
    DATABASE_URI = 'sqlite:///test.db'