class GitPilotErrors(Exception):
    """El error esperado cambiado a un mensaje apto para el usuario :)"""

class GitNotFoundError(GitPilotErrors):
    pass

class NotARepositoryError(GitPilotErrors):
    pass

class GitCommandError(GitPilotErrors):
    pass