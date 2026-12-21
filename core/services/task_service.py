from core.repositories.task_repository import TaskRepository, Task

class TaskService:
    def __init__(self, repository: TaskRepository):
        self._repo = repository

    def add(self, title: str, content: str) -> Task | None:
        return self._repo.add(title=title, content=content)

    def remove(self, id: str) -> Task | None:
        return self._repo.remove(id=id)

    def list_all(self) -> list[Task]:
        return self._repo.list_all()

    def get(self, id: str) -> Task | None:
        return self._repo.get(id)