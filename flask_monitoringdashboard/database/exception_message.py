from flask_monitoringdashboard.database import ExceptionMessage


def add_exception_message(session, message) -> int:
    """
    Adds an ExceptionMessage to the database if it does not already exist. Returns the id.
    """

    if exception_message is None:
        exception_message = ExceptionMessage(message=message)
        session.add(exception_message)
        session.flush()

    return exception_message.id
