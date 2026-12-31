from dataclasses import asdict, dataclass
from enum import StrEnum

"""
    para facilitar la configuración de la base de datos y de los backend soportados
"""
class DatasourceType(StrEnum):
    MYSQL = 'MySQL'
    SQALCHEMY = 'SQLAlchemy'
    SQLITE = 'SQLite'


class RepositoryType(StrEnum):
    LOCAL = 'Local'
    REMOTE = 'Remote'

@dataclass
class DbConfig:
    database_path: str = './instance/todo.db'
    repository_type: RepositoryType = RepositoryType.LOCAL
    datasource_type: DatasourceType = DatasourceType.SQLITE
    overwrite_database: bool = False

    def to_dict(self) -> dict:
        return asdict(self)
