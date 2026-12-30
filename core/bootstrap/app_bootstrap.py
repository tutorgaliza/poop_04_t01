import sqlite3
from contextlib import closing

from ..config.db_config import DatasourceType, DbConfig, RepositoryType
from ..data.datasources_impl.sqlite.sqlite_task_datasource import SqliteTaskDatasource
from ..repositories.task_repository import TaskRepository
from ..repositories_impl.local.local_task_repository import LocalTaskRepository
from ..services.task_service import TaskService


def sqlite_init(database: str = 'todo.db', overwrite: bool = False):
    # Configuración e inicialización de la conexión a la base de datos
    with closing(sqlite3.connect(database)) as conn:
        task_source = SqliteTaskDatasource(conn)
        task_source.create_table(overwrite=overwrite)

def create_connection(db_config: DbConfig = None) -> sqlite3.Connection:
    match db_config.datasource_type:
        case DatasourceType.MYSQL:
            ...
        case DatasourceType.SQALCHEMY:
            ...
        case DatasourceType.SQLITE:
            connection = sqlite3.Connection(db_config.database_path)
    return connection

def create_task_repository(
    db_conn: sqlite3.Connection | None = None,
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
            db_conn = db_conn or sqlite3.Connection(db_config.database_path)
            datasource = SqliteTaskDatasource(db_conn)

    match db_config.repository_type:
        case RepositoryType.REMOTE:
            ...
        case RepositoryType.LOCAL:
            repository = LocalTaskRepository(datasource)

    return repository

def create_task_service(
    db_conn: sqlite3.Connection | None = None,
    db_config: DbConfig = None,
) -> TaskService:
    task_repo = create_task_repository(db_conn= db_conn, db_config=db_config)
    return TaskService(task_repo)
