from abc import abstractmethod
from datetime import datetime
from enum import StrEnum
from typing import Any, Protocol, runtime_checkable

from ..dtos.task_dto import TaskDto


@runtime_checkable
class TaskFieldDatasource(StrEnum):
    ID = 'id'
    TITLE = 'title'
    CONTENT = 'content'
    COMPLETED = 'completed'
    CREATED = 'created'
    MODIFIED = 'modified'


@runtime_checkable
class TaskDatasource(Protocol):
    @abstractmethod
    def get_connection(self) -> Any: ...

    @abstractmethod
    def set_connection(self, connection: Any): ...

    @abstractmethod
    def create_table(self, overwrite: bool) -> bool:
        if not isinstance(overwrite, bool):
            raise TypeError(f'overwrite: {overwrite} debe ser un valor booleano')

    @abstractmethod
    def insert(
        self,
        id: str,
        title: str | None = None,
        content: str | None = None,
        completed: datetime | None = None,
        created: datetime | None = None,
        modified: datetime | None = None,
    ) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if title is not None and not isinstance(title, str):
            raise TypeError(f'title: {title} debe ser una cadena')
        if content is not None and not isinstance(content, str):
            raise TypeError(f'content: {content} debe ser una cadena')
        if completed is not None and not isinstance(completed, datetime):
            raise TypeError(f'completed: {completed} debe ser una fecha')
        if created is not None and not isinstance(created, datetime):
            raise TypeError(f'created: {created} debe ser una fecha')
        if modified is not None and not isinstance(modified, datetime):
            raise TypeError(f'modified: {modified} debe ser una fecha')

    @abstractmethod
    def update(
        self,
        id: str,
        title: str | None = None,
        content: str | None = None,
        completed: datetime | None = None,
        modified: datetime | None = None,
    ) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if title is not None and not isinstance(title, str):
            raise TypeError(f'title: {title} debe ser una cadena')
        if content is not None and not isinstance(content, str):
            raise TypeError(f'content: {content} debe ser una cadena')
        if completed is not None and not isinstance(completed, datetime):
            raise TypeError(f'completed: {completed} debe ser una fecha')
        if modified is not None and not isinstance(modified, datetime):
            raise TypeError(f'modified: {modified} debe ser una fecha')

    @abstractmethod
    def delete(self, id: str) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')

    @abstractmethod
    def select_all(
        self,
        sortedBy: TaskFieldDatasource = TaskFieldDatasource.CREATED,
        asc: bool = False,
    ) -> tuple[TaskDto, ...]:
        if not isinstance(sortedBy, str):
            raise TypeError(
                f'sortedBy: {sortedBy} debe ser un campo válido de la tarea'
            )
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')

    @abstractmethod
    def select(self, id: str) -> TaskDto | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')

    @abstractmethod
    def select_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskFieldDatasource = TaskFieldDatasource.CREATED,
        asc: bool = False,
    ) -> tuple[TaskDto, ...] | None:
        if not isinstance(ids, (str, tuple)):
            raise TypeError(f'ids: {ids} debe ser una cadena o tupla de cadenas')
        if not isinstance(sortedBy, str):
            raise TypeError(
                f'sortedBy: {sortedBy} debe ser un campo válido de la tarea'
            )
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')
