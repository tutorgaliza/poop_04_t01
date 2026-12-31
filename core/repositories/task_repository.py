from abc import abstractmethod
from datetime import datetime
from enum import StrEnum
from typing import Protocol

from ..data.datasources.task_datasource import TaskDatasource
from ..entities.task import Task, TaskField


class TaskRepository(Protocol):
    @abstractmethod
    def get_datasource() -> TaskDatasource: ...

    @abstractmethod
    def set_datasource(datasource: TaskDatasource) :
        if  not isinstance(datasource, TaskDatasource):
            raise TypeError(f'datasource: {datasource} debe ser un tipo TaskDatasource')

    @abstractmethod
    def add(self, title: str | None, content: str | None, completed: datetime | None) -> Task | None:
        if title is not None and not isinstance(title, str):
            raise TypeError(f'title: {title} debe ser una cadena')
        if content is not None and not isinstance(content, str):
            raise TypeError(f'content: {content} debe ser una cadena')
        if completed is not None and not isinstance(completed, datetime):
            raise TypeError(f'completed: {completed} debe ser una fecha')

    @abstractmethod
    def update(
        self,
        id: str,
        title: str | None,
        content: str | None,
        completed: datetime | None,
    ) -> Task | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if title is not None and not isinstance(title, str):
            raise TypeError(f'title: {title} debe ser una cadena')
        if content is not None and not isinstance(content, str):
            raise TypeError(f'content: {content} debe ser una cadena')
        if completed is not None and not isinstance(completed, datetime):
            raise TypeError(f'completed: {completed} debe ser una fecha')

    @abstractmethod
    def remove(self, id: str) -> Task | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')

    @abstractmethod
    def get_all(
        self, sortedBy: TaskField, asc: bool = False
    ) -> list[Task]:
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')

    @abstractmethod
    def get_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> tuple[Task] | None:
        if not isinstance(ids, (str, tuple)):
            raise TypeError(f'ids: {ids} debe ser una cadena o tupla de cadenas')
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')

    @abstractmethod
    def get(
        self, id: str, sortedBy: TaskField, asc: bool = False
    ) -> Task | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')
