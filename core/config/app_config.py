from enum import StrEnum

class DatasourceType(StrEnum):
    MYSQL = 'MySQL'
    SQALCHEMY = 'SQLAlchemy'
    SQLITE = 'SQLite'

class RepositoryType(StrEnum):
    LOCAL = 'Local'
    REMOTE = 'Remote'
