from flask_monitoringdashboard import config
from flask_monitoringdashboard.core.logger import log

PRIMITIVES = (bool, bytes, float, int, str)


from flask_monitoringdashboard import config
from flask_monitoringdashboard.core.logger import log

PRIMITIVES = (bool, bytes, float, int, str)


def recursive_group_by(argument):
    """
    Returns the result of the given argument. The result is computed as:
    - If the argument is a primitive (i.e. str, bool, int, ...) return its value.
    - If the argument is a function, call the function.
    - If the argument is iterable (i.e. list or tuple), compute the result by iterating over the
        argument
    Return type is always a string
    """
    if isinstance(argument, PRIMITIVES):
        return str(argument)
    elif callable(argument):
        return recursive_group_by(argument())
    elif isinstance(argument, (list, tuple)):
        return ','.join(recursive_group_by(item) for item in argument)
    else:
        return str(argument)


def get_group_by():
    """
    :return: a string with the value
    """
    group_by = None
    try:
        if config.group_by:
            group_by = recursive_group_by(config.group_by)
    except Exception as e:
        log('Can\'t execute group_by function: {}'.format(e))
    return str(group_by)


def get_group_by():
    """
    :return: a string with the value
    """
    group_by = None
    try:
        if config.group_by:
            group_by = recursive_group_by(config.group_by)
    except Exception as e:
        log('Can\'t execute group_by function: {}'.format(e))
    return str(group_by)
