from enum import StrEnum


class DatasourceType(StrEnum):
    MYSQL = 'MySQL'
    SQALCHEMY = 'SQLAlchemy'
    SQLITE = 'SQLite'


class RepositoryType(StrEnum):
    LOCAL = 'Local'
    REMOTE = 'Remote'


class AppConfig:
    def __init__(
        self,
        database_name: str,
        repository_type: RepositoryType,
        datasource_type: DatasourceType,
        overwrite_database: bool = False,
    ):
        self.repository_type = repository_type
        self.datasource_type = datasource_type
        self.database_name = database_name
        self.overwrite_database = overwrite_database


app_config = AppConfig(
    database_name='todo.db',
    repository_type=RepositoryType.REMOTE,
    datasource_type=DatasourceType.SQLITE,
)
