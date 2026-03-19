from flask_monitoringdashboard.database import ExceptionMessage


def add_exception_message(session, message) -> int:
    """
    Adds an ExceptionMessage to the database if it does not already exist. Returns the id.
    """
    exception_message = (
        session.query(ExceptionMessage).filter_by(message=message).first()
    )

    return exception_message.id
