def get_rules(endpoint_name=None):
    """
    :param endpoint_name: if specified, only return the available rules to that endpoint
    :return: A list of the current rules in the attached Flask app
    """
    """TODO: Implement this function"""
    from flask import current_app
    
    rules = list(current_app.url_map.iter_rules())
    
    if endpoint_name is not None:
        rules = [rule for rule in rules if rule.endpoint == endpoint_name]
    
    return rules
