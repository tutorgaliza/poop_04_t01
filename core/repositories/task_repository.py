from abc import abstractmethod
from datetime import datetime
from typing import Protocol

from ..entities.task import Task


class TaskRepository(Protocol):
    @abstractmethod
    def add(
        self,
        id: str,
        title: str,
        content: str,
        completed: datetime,
        created: datetime,
        modified: datetime,
    ) -> Task | None: ...

    @abstractmethod
    def remove(self, id: str) -> Task | None: ...

    @abstractmethod
    def list_all(self) -> list[Task]: ...

    @abstractmethod
    def get(self, id: str) -> Task | None: ...
