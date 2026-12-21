from abc import abstractmethod
from typing import Protocol

from ..entities.task import Task


class TaskRepository(Protocol):
    @abstractmethod
    def add(self, title: str, content: str) -> Task | None: ...

    @abstractmethod
    def remove(self, id: str) -> Task | None: ...

    @abstractmethod
    def list_all(self) -> list[Task]: ...
    
    @abstractmethod
    def get(self, id: str) -> Task | None: ...
