# Module-level dictionary to store blueprints
_blueprints = {}


def get_blueprint(endpoint_name):
    """TODO: Implement this function"""
    return _blueprints.get(endpoint_name)
