from datetime import datetime

from core.repositories.task_repository import Task, TaskField, TaskRepository


class TaskService:
    def __init__(self, repository: TaskRepository):
        self._repo = repository

    def add(
        self,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        return self._repo.add(title=title, content=content, completed=completed)

    def update(
        self,
        id: str,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        return self._repo.update(
            id=id, title=title, content=content, completed=completed
        )

    def remove(self, id: str) -> Task | None:
        return self._repo.remove(id=id)

    def get_all(
        self,
        sortedBy: TaskField= TaskField.MODIFIED,
        sortedHow: str = 'asc',
    ) -> list[Task]:
        return self._repo.get_all(sortedBy=sortedBy, asc=sortedHow.lower()=='asc')

    def get(
        self,
        id: str,
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> Task | None:
        return self._repo.get(id=id, sortedBy=sortedBy, asc=asc)

    def get_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> tuple[Task] | None:
        return self._repo.get_many(ids=ids, sortedBy=sortedBy, asc=asc)
