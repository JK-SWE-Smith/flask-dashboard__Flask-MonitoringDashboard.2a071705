from flask_monitoringdashboard.database import User, session_scope
from flask_monitoringdashboard import config


def get_user(username, password):
    """Validates the username and password and returns an User-object if both are valid.
    In case the User-table is empty, a user with default credentials is added.
    """

    return None


def get_all_users(session):
    """TODO: Implement this function"""
    return session.query(User).all()
