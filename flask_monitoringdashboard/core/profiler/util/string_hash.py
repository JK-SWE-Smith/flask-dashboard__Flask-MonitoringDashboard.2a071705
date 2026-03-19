"""
Class used for hashing the paths.
"""


class StringHash(object):

    def __init__(self):
        """Initialize the hash mappings and counter."""
        self._string_to_id = {}
        self._id_to_string = {}
        self._counter = 0

    def hash(self, string):
        """
        Performs the following reduction:

        hash('abc') ==> 0
        hash('def') ==> 1
        hash('abc') ==> 0

        :param string: the string to be hashed
        :return: a unique int for every string.
        """
        if string in self._string_to_id:
            return self._string_to_id[string]
        else:
            self._string_to_id[string] = self._counter
            self._id_to_string[self._counter] = string
            self._counter += 1
            return self._string_to_id[string]

    def unhash(self, hash):
        """ Opposite of hash.

        unhash(hash('abc')) == 'abc

        :param hash: string to be unhashed
        :return: the value that corresponds to the given hash
        """
        return self._id_to_string[hash]
