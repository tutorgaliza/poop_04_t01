import sqlite3

from ..config.db_config import DatasourceType, DbConfig, RepositoryType
from ..data.datasources_impl.sqlite.sqlite_task_datasource import SqliteTaskDatasource
from ..repositories.task_repository import TaskRepository
from ..repositories_impl.local.local_task_repository import LocalTaskRepository


def create_task_repository(
    db_connection: sqlite3.Connection | None = None,
    db_config: DbConfig = None
) -> TaskRepository:
    if db_config is None:
        db_config = DbConfig()

    match db_config.datasource_type:
        case DatasourceType.MYSQL:
            ...
        case DatasourceType.SQALCHEMY:
            ...
        case DatasourceType.SQLITE:
            db_conn = db_connection or sqlite3.Connection(db_config.database_path)
            datasource = SqliteTaskDatasource(db_conn)

    match db_config.repository_type:
        case RepositoryType.REMOTE:
            ...
        case RepositoryType.LOCAL:
            repository = LocalTaskRepository(datasource)

    return repository