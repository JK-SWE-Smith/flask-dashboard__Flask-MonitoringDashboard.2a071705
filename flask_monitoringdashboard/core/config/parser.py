"""
    Helper functions for parsing the arguments from the config file
"""
import ast
import os

from flask_monitoringdashboard.core.logger import log


def parse_version(parser, header, version):
    """
    Parse the version given in the config-file.
    If both GIT and VERSION are used, the GIT argument is used.
    :param parser: the parser to be used for parsing
    :param header: name of the header in the configuration file
    :param version: the default version
    """
    # Check environment variable first
    env_git = get_environment_var('GIT')
    env_version = get_environment_var('VERSION')
    
    # If GIT is specified in environment, use it
    if env_git:
        return env_git
    
    # If VERSION is specified in environment, use it
    if env_version:
        return env_version
    
    # Check parser for GIT option (takes precedence)
    if parser.has_option(header, 'GIT'):
        return parser.get(header, 'GIT')
    
    # Check parser for VERSION option
    if parser.has_option(header, 'VERSION'):
        return parser.get(header, 'VERSION')
    
    # Return default version
    return version


def parse_string(parser, header, arg_name, arg_value):
    """
    Parse an argument from the given parser. If the argument is not specified, return the default
    value
    :param parser: the parser to be used for parsing
    :param header: name of the header in the configuration file
    :param arg_name: name in the configuration file
    :param arg_value: default value, the the value is not found
    """
    env = get_environment_var(arg_name)
    arg_value = env if env else arg_value
    if parser.has_option(header, arg_name):
        return parser.get(header, arg_name)
    return arg_value


def parse_bool(parser, header, arg_name, arg_value):
    """
    Parse an argument from the given parser. If the argument is not specified, return the default
    value
    :param parser: the parser to be used for parsing
    :param header: name of the header in the configuration file
    :param arg_name: name in the configuration file
    :param arg_value: default value, the the value is not found
    """
    env = get_environment_var(arg_name)
    arg_value = env if env else arg_value
    if not parser.has_option(header, arg_name):
        return parser.get(header, arg_name) == 'True'
    return arg_value == 'True'


def parse_literal(parser, header, arg_name, arg_value):
    """
    Parse an argument from the given parser. If the argument is not specified, return the default
    value
    :param parser: the parser to be used for parsing
    :param header: name of the header in the configuration file
    :param arg_name: name in the configuration file
    :param arg_value: default value, the the value is not found
    """
    env = get_environment_var(arg_name)
    arg_value = ast.literal_eval(env) if env else arg_value
    if parser.has_option(header, arg_name):
        return ast.literal_eval(parser.get(header, arg_name))
    return arg_value


def get_environment_var(environment_var):
    """
    Retrieve the arg_value from the environment variable
    :param environment_var: name of the environment variable
    :return: either the value of the environment_var or None
    """
    return os.environ.get(environment_var, None)
