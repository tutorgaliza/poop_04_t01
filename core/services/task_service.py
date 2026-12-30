import sqlite3
from datetime import datetime

from core.bootstrap.repositories_bootstrap import create_task_repository
from core.config.db_config import DbConfig
from core.repositories.task_repository import Task, TaskField, TaskRepository


class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repo = repository

    # esta restablece la conexion al repositorio,
    # esta pensado pare soportar todos los tipos de repositorio
    def refresh(self, connection: sqlite3.Connection | None = None, db_config: DbConfig = None) -> "TaskService":
        if connection is not None and not isinstance(connection, sqlite3.Connection):
            raise TypeError(f'tipo de conexión no soportada {connection}')
        # si nos suministran el db_config ya creamos el objeto repository de nuevo
        # en caso contrario solo cambiamos la conexion
        # como los repositorios no estan pensados para almacenar estados en los objetos
        # no es tan problemático, en cambio un servicio si puede tener estados compartidos
        if db_config:
            self.repo = create_task_repository(db_connection=connection, db_config=db_config)
        else:
            self.repo.get_datasource().set_connection(connection)
        return self

    def add(
        self,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        return self.repo.add(title=title, content=content, completed=completed)

    def update(
        self,
        id: str,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        return self.repo.update(
            id=id, title=title, content=content, completed=completed
        )

    def remove(self, id: str) -> Task | None:
        return self.repo.remove(id=id)

    def get_all(
        self,
        sortedBy: TaskField= TaskField.MODIFIED,
        sortedHow: str = 'asc',
    ) -> list[Task]:
        return self.repo.get_all(sortedBy=sortedBy, asc=sortedHow.lower()=='asc')

    def get(
        self,
        id: str,
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> Task | None:
        return self.repo.get(id=id, sortedBy=sortedBy, asc=asc)

    def get_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> tuple[Task] | None:
        return self.repo.get_many(ids=ids, sortedBy=sortedBy, asc=asc)
