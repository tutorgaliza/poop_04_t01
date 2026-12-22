from sqlite3 import Connection, connect

from ..config.app_config import AppConfig, DatasourceType, RepositoryType, app_config
from ..data.datasources_impl.sqlite.sqlite_task_datasource import SqliteTaskDatasource
from ..repositories_impl.remote.remote_task_repository import RemoteTaskRepository, Task
from ..services.task_service import TaskService


def sqlite_init(database: str = 'todo.db', overwrite: bool = False) -> Connection:
    # Configuración e inicialización de la conexión a la base de datos
    # Creación de las implementaciones concretas de fuentes de datos y repositorios
    conn = connect(database)
    task_source = SqliteTaskDatasource(conn)
    task_source.create_table(overwrite=overwrite)
    return conn


def task_service(
    app_config: AppConfig = app_config,
) -> TaskService:
    match app_config.datasource_type:
        case DatasourceType.MYSQL:
            ...
        case DatasourceType.SQALCHEMY:
            ...
        case DatasourceType.SQLITE:
            datasource = SqliteTaskDatasource(sqlite_init(overwrite=app_config.overwrite_database))

    match app_config.repository_type:
        case RepositoryType.LOCAL:
            ...
        case RepositoryType.REMOTE:
            repository = RemoteTaskRepository(datasource)

    return TaskService(repository)
