from flask_monitoringdashboard.core.profiler.util.string_hash import StringHash

STRING_SPLIT = '->'
LINE_SPLIT = ':'


from flask_monitoringdashboard.core.profiler.util.string_hash import StringHash

STRING_SPLIT = '->'
LINE_SPLIT = ':'


class PathHash(object):
    """
    Used for encoding the stacktrace.
    A stacktrace can be seen by a list of tuples (filename and linenumber): e.g. [(fn1, 25),
    (fn2, 30)]
    this is encoded as a string:

        encoded = 'fn1:25->fn2->30'

    However, the filename could possibly contain '->', therefore the filename is hashed into a
    number.
    So, the encoding becomes:

        encoded = '0:25->1:30'
    """

    def __init__(self):
        """Initialize the PathHash with a StringHash instance and storage for current path."""
        self._string_hash = StringHash()
        self._current_path = ''
        self._hash_to_fn = {}

    def set_path(self, path):
        """Set the current path."""
        self._current_path = path

    def get_path(self, fn, ln):
        """
        :param fn: String with the filename
        :param ln: line number
        :return: Encoded path name.
        """
        return self._encode(fn, ln)

    def append(self, fn, ln):
        """
        Concatenate the current_path with the new path.
        :param fn: filename
        :param ln: line number
        :return: The new current_path
        """
        encoded = self._encode(fn, ln)
        if self._current_path:
            self._current_path = self._current_path + STRING_SPLIT + encoded
        else:
            self._current_path = encoded
        return self._current_path

    def _encode(self, fn, ln):
        """
        Encoded fn and ln in the following way:
            _encode(fn, ln) => hash(fn):ln
        :param fn: filename (string)
        :param ln: linenumber (int)
        :return: String with the hashed filename, and linenumber
        """
        hashed_fn = self._string_hash.hash_string(fn)
        # Store mapping for decoding
        self._hash_to_fn[hashed_fn] = fn
        return '{}{}{}'.format(hashed_fn, LINE_SPLIT, ln)

    def _decode(self, string):
        """ Opposite of _encode

        Example: _decode('0:12') => ('fn1', 12)
        """
        parts = string.split(LINE_SPLIT)
        hashed_fn = parts[0]
        ln = int(parts[1])
        fn = self._hash_to_fn.get(hashed_fn, hashed_fn)
        return fn, ln

    @staticmethod
    def get_indent(path):
        """
        Compute the amount of callers given a path.
        :param path: the path from the root to the statement
        :return: an integer
        """
        if not path:
            return 0
        return path.count(STRING_SPLIT)

    def get_code(self, path):
        """
        :param path: only take the last tuple of the path. the last part contains the code line,
        but hashed.
        :return: the line of code, based on the given path
        """
        if not path:
            return ''
        parts = path.split(STRING_SPLIT)
        last_part = parts[-1]
        fn, ln = self._decode(last_part)
        return fn, ln

    def get_last_fn_ln(self, string):
        """Get the last filename and line number from an encoded path string."""
        if not string:
            return None, None
        parts = string.split(STRING_SPLIT)
        last_part = parts[-1]
        return self._decode(last_part)

    def get_stacklines_path(self, stack_lines, index):
        """
        Used for grouping multiple requests
        :param stack_lines: list of StackLine objects.
        :param index: index in the stack_lines, so 0 <= index < len(stack_lines)
        :return: the StackLinePath that belongs to the given index
        """
        if index < 0 or index >= len(stack_lines):
            return None
        return stack_lines[index].path
