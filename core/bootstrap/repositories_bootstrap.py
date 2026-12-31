import sqlite3

from ..config.db_config import DatasourceType, DbConfig, RepositoryType
from ..data.datasources_impl.sqlite.sqlite_task_datasource import SqliteTaskDatasource
from ..repositories.task_repository import TaskRepository
from ..repositories_impl.local.local_task_repository import LocalTaskRepository
from .databases_bootstrap import create_connection


class RepositoryError(Exception):
    pass

def create_task_repository(
    db_config: DbConfig,
    db_connection: sqlite3.Connection | None = None,
) -> TaskRepository:
    datasource = None
    repository = None
    match db_config.datasource_type:
        case DatasourceType.MYSQL:
            ...
        case DatasourceType.SQALCHEMY:
            ...
        case DatasourceType.SQLITE:
            datasource = SqliteTaskDatasource(db_connection)


    if datasource:
        match db_config.repository_type:
            case RepositoryType.REMOTE:
                ...
            case RepositoryType.LOCAL:
                repository = LocalTaskRepository(datasource)
    if repository is None:
        raise RepositoryError('No se puedo crear el repositorio de la tarea')
    return repository