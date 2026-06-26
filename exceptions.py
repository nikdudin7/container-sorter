class ContainerError(Exception):
    """Базовое исключение для всех ошибок, связанных с контейнерами."""
    pass

class InvalidInputError(ContainerError):
    """Исключение для некорректного ввода пользователя."""
    pass

class NoSolutionError(ContainerError):
    """Исключение для случая, когда задача не имеет решения."""
    pass

class StackError(ContainerError):
    """Исключение для ошибок работы со стеком."""
    pass

class InvalidDataError(ContainerError):
    """Исключение для некорректных данных (в файле или при вводе)."""
    pass

