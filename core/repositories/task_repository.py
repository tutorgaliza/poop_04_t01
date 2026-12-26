from abc import abstractmethod
from datetime import datetime
from enum import StrEnum
from typing import Protocol

from ..entities.task import Task


class TaskFieldRepository(StrEnum):
    ID = 'id'
    TITLE = 'title'
    CONTENT = 'content'
    COMPLETED = 'completed'
    CREATED = 'created'
    MODIFIED = 'modified'


class TaskRepository(Protocol):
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
        self, sortedBy: TaskFieldRepository, asc: bool = False
    ) -> list[Task]:
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')

    @abstractmethod
    def get_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskFieldRepository = TaskFieldRepository.MODIFIED,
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
        self, id: str, sortedBy: TaskFieldRepository, asc: bool = False
    ) -> Task | None:
        if not isinstance(id, str):
            raise TypeError(f'id: {id} debe ser una cadena')
        if not isinstance(sortedBy, str):
            raise TypeError(f'sortedBy: {sortedBy} debe ser un campo válido de la tarea')
        if not isinstance(asc, bool):
            raise TypeError(f'asc: {asc} debe ser un valor booleano')
