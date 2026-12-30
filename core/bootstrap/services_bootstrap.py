import sqlite3

from ..config.db_config import DbConfig
from ..services.task_service import TaskService
from .repositories_bootstrap import create_task_repository


def create_task_service(
    db_conn: sqlite3.Connection | None = None,
    db_config: DbConfig = None,
) -> TaskService:
    task_repo = create_task_repository(db_connection= db_conn, db_config=db_config)
    return TaskService(task_repo)
