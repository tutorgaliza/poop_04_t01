from sqlite3 import Connection, connect

from ..data.datasources_impl.sqlite.sqlite_task_datasource import SqliteTaskDatasource
from ..repositories_impl.remote.remote_task_repository import RemoteTaskRepository, Task
from ..services.task_service import TaskService
from ..config.app_config import DatasourceType, RepositoryType


def sqlite_init(database: str = 'todo.db') -> Connection:
    # Configuración e inicialización de la conexión a la base de datos
    # Creación de las implementaciones concretas de fuentes de datos y repositorios
    conn = connect(database)
    task_source = SqliteTaskDatasource(conn)
    # task_source.create_table(overwrite=True)
    task_source.create_table()
    return conn


def task_service(
    repository_type: RepositoryType = RepositoryType.REMOTE,
    datasource_type: DatasourceType = DatasourceType.SQLITE,
) -> TaskService:
    match datasource_type:
        case DatasourceType.MYSQL:
            ...
        case DatasourceType.SQALCHEMY:
            ...
        case DatasourceType.SQLITE:
            datasource = SqliteTaskDatasource(sqlite_init())

    match repository_type:
        case RepositoryType.LOCAL:
            ...
        case RepositoryType.REMOTE:
            repository = RemoteTaskRepository(datasource)

    return TaskService(repository)
