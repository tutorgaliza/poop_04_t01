from datetime import datetime

from ...data.datasources.task_datasource import (
    TaskDatasource,
    TaskDto,
    TaskFieldDatasource,
)
from ...entities.task import Task
from ...repositories.task_repository import TaskRepository, TaskFieldRepository


class RemoteTaskRepository(TaskRepository):
    def __init__(self, datasource: TaskDatasource):
        self._datasource = datasource

    def add(
        self,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        super().add(title=title, content=content, completed=completed)
        task = self._datasource.insert(
            title=title, content=content, completed=completed
        )
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    def update(
        self,
        id: str,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        super().update(id=id, title=title, content=content, completed=completed)
        task = self._datasource.update(
            id=id, title=title, content=content, completed=completed
        )
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    def remove(self, id: str) -> Task | None:
        super().remove(id=id)
        task = self._datasource.delete(id)
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    def get_all(
        self,
        sortedBy: TaskFieldRepository = TaskFieldRepository.MODIFIED,
        asc: bool = False,
    ) -> tuple[Task]:
        super().get_all(sortedBy=sortedBy, asc=asc)
        return tuple(
            Task(**task.to_dict())
            for task in self._datasource.select_all(
                sortedBy=TaskFieldDatasource(sortedBy), asc=asc
            )
        )

    def get(
        self,
        id: str,
        sortedBy: TaskFieldRepository = TaskFieldRepository.MODIFIED,
        asc: bool = False,
    ) -> Task | None:
        super().get(id=id, sortedBy=sortedBy, asc=asc)
        task = self._datasource.select(
            id=id, sortedBy=TaskFieldDatasource(sortedBy), asc=asc
        )
        if task is not None:
            return RemoteTaskRepository.task_from_dto(task)

    def get_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskFieldRepository = TaskFieldRepository.MODIFIED,
        asc: bool = False,
    ) -> tuple[Task] | None:
        super().get_many(ids=ids, sortedBy=sortedBy, asc=asc)
        tasks = self._datasource.select_many(
            ids=ids, sortedBy=TaskFieldDatasource(sortedBy), asc=asc
        )
        if tasks:
            return tuple(RemoteTaskRepository.task_from_dto(task) for task in tasks)

    @staticmethod
    def task_from_dto(task: TaskDto) -> Task:
        return Task(**task.to_dict())
