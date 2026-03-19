from flask_monitoringdashboard.database import CodeLine


def get_code_line(session, fn, ln, name, code):
    """
    Get a CodeLine object from a given quadruple of fn, ln, name, code. If the CodeLine object
    doesn't already exist, a new one is created in the database.
    :param session: session for the database
    :param fn: filename (string)
    :param ln: line_number of the code (int)
    :param name: function name (string)
    :param code: line of code (string)
    :return: a CodeLine object
    """
    """TODO: Implement this function"""
    # Query for an existing CodeLine with matching parameters
    code_line = session.query(CodeLine).filter(
        CodeLine.fn == fn,
        CodeLine.ln == ln,
        CodeLine.name == name,
        CodeLine.code == code
    ).first()
    
    # If not found, create a new one
    if code_line is None:
        code_line = CodeLine(fn=fn, ln=ln, name=name, code=code)
        session.add(code_line)
    
    return code_line
