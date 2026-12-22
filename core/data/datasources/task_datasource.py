from abc import abstractmethod
from typing import Protocol
from datetime import datetime

from ..dtos.task_dto import TaskDto


class TaskDatasource(Protocol):
    @abstractmethod
    def create_table(self, overwrite: bool) -> bool: ...

    @abstractmethod
    def insert(
        self,
        id: str,
        title: str,
        content: str,
        completed: datetime,
        created: datetime,
        modified: datetime,
    ) -> TaskDto | None: ...

    @abstractmethod
    def update(
        self,
        id: str,
        title: str,
        content: str,
        completed: datetime,
        modified: datetime,
    ) -> TaskDto | None: ...

    @abstractmethod
    def delete(self, id: str) -> TaskDto | None: ...

    @abstractmethod
    def select_all(self) -> list[TaskDto]: ...

    @abstractmethod
    def select(self, id: str) -> TaskDto | None: ...

    @abstractmethod
    def generate_id(self) -> str: ...
