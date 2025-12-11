from functools import wraps


def check_arguments(*expected_types):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if len(args) < len(expected_types):
                raise TypeError("Not enough arguments")

            for expected, value in zip(expected_types, args):
                if not isinstance(value, expected):
                    raise TypeError("Invalid argument type")

            return func(*args, **kwargs)

        return wrapper

    return decorator
