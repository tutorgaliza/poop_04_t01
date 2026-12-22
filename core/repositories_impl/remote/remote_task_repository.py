from datetime import datetime

from ...data.datasources.task_datasource import TaskDatasource, TaskDto
from ...entities.task import Task
from ...repositories.task_repository import TaskRepository


class RemoteTaskRepository(TaskRepository):
    def __init__(self, datasource: TaskDatasource):
        self._datasource = datasource

    def add(
        self,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        task = self._datasource.insert(title=title, content=content, completed=completed)
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    def update(
        self,
        id: str,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        task = self._datasource.update(id=id,title=title, content=content, completed=completed)
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    def remove(self, id: str) -> Task | None:
        task = self._datasource.delete(id)
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    def list_all(self) -> list[Task]:
        return [Task(**task.to_dict()) for task in self._datasource.select_all()]

    def get(self, id: str) -> Task | None:
        task = self._datasource.select(id)
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    @staticmethod
    def task_from_dto(task: TaskDto) -> Task:
        return Task(**task.to_dict())
