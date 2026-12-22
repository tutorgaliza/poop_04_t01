from abc import abstractmethod
from datetime import datetime
from typing import Protocol

from ..entities.task import Task


class TaskRepository(Protocol):
    @abstractmethod
    def add(
        self,
        title: str,
        content: str,
        completed: datetime
    ) -> Task | None: ...

    @abstractmethod
    def update(
        self,
        id: str,
        title: str,
        content: str,
        completed: datetime,
        modified: datetime,
    ) -> Task | None: ...

    @abstractmethod
    def remove(self, id: str) -> Task | None: ...

    @abstractmethod
    def list_all(self) -> list[Task]: ...

    @abstractmethod
    def get(self, id: str) -> Task | None: ...
