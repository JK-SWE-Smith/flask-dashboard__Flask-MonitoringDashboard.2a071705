"""
Contains all functions that access an StackLine object.
"""

from sqlalchemy import desc, distinct
from sqlalchemy.orm import joinedload

from flask_monitoringdashboard.database import StackLine, Request
from flask_monitoringdashboard.database.code_line import get_code_line


def add_stack_line(session, request_id, position, indent, duration, code_line):
    """
    Adds a StackLine to the database (and possibly a CodeLine)
    :param session: Session for the database
    :param request_id: id of the request
    :param position: position of the StackLine
    :param indent: indent-value
    :param duration: duration of this line (in ms)
    :param code_line: quadruple that consists of: (filename, line_number, function_name, code)
    """
    # Get or create the CodeLine
    code = get_code_line(session, *code_line)
    
    # Create the StackLine
    stack_line = StackLine(
        request_id=request_id,
        position=position,
        indent=indent,
        duration=duration,
        code_line_id=code.id
    )
    
    # Add and commit
    session.add(stack_line)
    session.commit()


def get_profiled_requests(session, endpoint_id, offset, per_page):
    """
    Gets the requests of an endpoint sorted by request time, together with the stack lines.
    :param session: session for the database
    :param endpoint_id: filter profiled requests on this endpoint
    :param offset: number of items to skip
    :param per_page: number of items to return
    :return: A list with tuples. Each tuple consists first of a Request-object, and the second part
    of the tuple is a list of StackLine-objects.
    """
    # Query requests filtered by endpoint_id, ordered by id descending (most recent first),
    # with pagination applied via offset and limit
    requests = (
        session.query(Request)
        .filter(Request.endpoint_id == endpoint_id)
        .order_by(desc(Request.id))
        .offset(offset)
        .limit(per_page)
        .options(joinedload(Request.stack_lines).joinedload(StackLine.code))
        .all()
    )
    
    # Convert each Request into a tuple (Request, list of StackLine objects)
    return [(req, req.stack_lines) for req in requests]


def get_grouped_profiled_requests(session, endpoint_id):
    """
    Gets the grouped stack lines of all requests of an endpoint.
    :param session: session for the database
    :param endpoint_id: filter profiled requests on this endpoint
    :return: A list with tuples. Each tuple consists first of a Request-object, and the second part
    of the tuple is a list of StackLine-objects.
    """
    t = (
        session.query(distinct(StackLine.request_id).label('id'))
        .filter(Request.endpoint_id == endpoint_id)
        .join(Request.stack_lines)
        .order_by(StackLine.request_id.desc())
        .limit(100)
        .subquery('t')
    )
    # Limit the number of results by 100, otherwise the profiler gets too large
    # and the page doesn't load anymore. We show the most recent 100 requests.
    result = (
        session.query(Request)
        .join(Request.stack_lines)
        .filter(Request.id == t.c.id)
        .order_by(desc(Request.id))
        .options(joinedload(Request.stack_lines).joinedload(StackLine.code))
        .all()
    )
    session.expunge_all()
    return result
