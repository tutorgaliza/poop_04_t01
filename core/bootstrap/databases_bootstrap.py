import sqlite3
from contextlib import closing

from ..config.db_config import DatasourceType, DbConfig
from ..data.datasources_impl.sqlite.sqlite_task_datasource import SqliteTaskDatasource


def sqlite_init(database: str = 'todo.db', overwrite: bool = False):
    # Configuración e inicialización de la conexión a la base de datos
    with closing(sqlite3.connect(database)) as conn:
        task_source = SqliteTaskDatasource(conn)
        task_source.create_table(overwrite=overwrite)

def create_connection(db_config: DbConfig) -> sqlite3.Connection:
    if not db_config.database_path:
        raise ConnectionError('Falta el path de conexión a la base de datos')
    connection = None
    match db_config.datasource_type:
        case DatasourceType.MYSQL:
            ...
        case DatasourceType.SQALCHEMY:
            ...
        case DatasourceType.SQLITE:
            connection = sqlite3.Connection(db_config.database_path)
    if connection is None:
        raise ConnectionError('No se pudo establecer la conexión a la base de datos')
    return connection
