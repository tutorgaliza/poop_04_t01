from abc import abstractmethod
from typing import Protocol, Any
from datetime import datetime
from enum import StrEnum

from ..dtos.task_dto import TaskDto


class TaskFieldDatasource(StrEnum):
    ID = 'id'
    TITLE = 'title'
    CONTENT = 'content'
    COMPLETED = 'completed'
    CREATED = 'created'
    MODIFIED = 'modified'


class TaskDatasource(Protocol):
    @abstractmethod
    def get_connection(self) -> Any: ...

    @abstractmethod
    def set_connection(self, connection: Any) : ...

    @abstractmethod
    def create_table(self, overwrite: bool) -> bool:
        if not isinstance(overwrite, bool):
            raise TypeError(f'overwrite: {overwrite} debe ser un valor booleano')

    @abstractmethod
    def insert(
        self,
        id: str,
        title: str | None,
        content: str | None,
        completed: datetime | None,
        created: datetime,
        modified: datetime,
    ) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if title is not None and not isinstance(title, str):
            raise TypeError(f'title: {title} debe ser una cadena')
        if content is not None and not isinstance(content, str):
            raise TypeError(f'content: {content} debe ser una cadena')
        if completed is not None and not isinstance(completed, datetime):
            raise TypeError(f'completed: {completed} debe ser una fecha')
        if not isinstance(created, datetime):
            raise TypeError(f'created: {created} debe ser una fecha')
        if not isinstance(modified, datetime):
            raise TypeError(f'modified: {modified} debe ser una fecha')

    @abstractmethod
    def update(
        self,
        id: str,
        title: str | None,
        content: str | None,
        completed: datetime | None,
        modified: datetime,
    ) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if title is not None and not isinstance(title, str):
            raise TypeError(f'title: {title} debe ser una cadena')
        if content is not None and not isinstance(content, str):
            raise TypeError(f'content: {content} debe ser una cadena')
        if completed is not None and not isinstance(completed, datetime):
            raise TypeError(f'completed: {completed} debe ser una fecha')
        if not isinstance(modified, datetime):
            raise TypeError(f'modified: {modified} debe ser una fecha')

    @abstractmethod
    def delete(self, id: str) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')

    @abstractmethod
    def select_all(
        self, sortedBy: TaskFieldDatasource, asc: bool = False
    ) -> tuple[TaskDto]:
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')

    @abstractmethod
    def select(
        self, id: str, sortedBy: TaskFieldDatasource, asc: bool = False
    ) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')

    @abstractmethod
    def select_many(
            self,
            ids: str | tuple[str],
            sortedBy: TaskFieldDatasource = TaskFieldDatasource.MODIFIED,
            asc: bool = False,
        ) -> tuple[TaskDto] | None:
        if not isinstance(ids, (str, tuple)):
            raise TypeError(f'ids: {ids} debe ser una cadena o tupla de cadenas')
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')

    @abstractmethod
    def generate_id(self) -> str: ...
