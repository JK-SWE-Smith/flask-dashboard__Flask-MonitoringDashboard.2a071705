from colorhash import ColorHash
from flask_monitoringdashboard import config
import re


def get_color(hash):
    """
    Returns an rgb-color (as string, which can be using in plotly) from a given hash,
    if no color for that string was specified in the config file.
    :param hash: the string that is translated into a color
    :return: a color (as string)
    """
    # Check if there's a custom color defined in the config for this hash
    if hasattr(config, 'custom_colors') and hash in config.custom_colors:
        return config.custom_colors[hash]
    
    # Generate color using ColorHash
    color_hash = ColorHash(hash)
    # Convert the rgb tuple to an rgb string for plotly
    return f"rgb({color_hash.rgb[0]}, {color_hash.rgb[1]}, {color_hash.rgb[2]})"
