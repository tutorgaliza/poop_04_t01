from abc import abstractmethod
from typing import Protocol

from ..dtos.task_dto import TaskDto


class TaskDatasource(Protocol):
    @abstractmethod
    def create_table(self, overwrite: bool) -> bool: ...

    @abstractmethod
    def insert(self, id:str, title:str, content:str) -> TaskDto | None: ...

    @abstractmethod
    def delete(self, id:str) -> TaskDto | None: ...

    @abstractmethod
    def select_all(self) -> list[TaskDto]: ...

    @abstractmethod
    def select(self, id: str) -> TaskDto | None: ...

    @abstractmethod
    def generate_id(self) -> str: ...
