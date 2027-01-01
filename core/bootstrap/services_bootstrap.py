import sqlite3

from core.config.db_config import DbConfig
from core.services.task_service import TaskService

from .repositories_bootstrap import create_task_repository


class ServiceError(Exception):
    pass

def create_task_service(
    db_config: DbConfig,
    db_conn: sqlite3.Connection | None = None,
) -> TaskService:
    task_repo = create_task_repository(db_connection= db_conn, db_config=db_config)
    if task_repo is None:
        raise ServiceError("No se pudo crear el servicio")
    return TaskService(task_repo)
