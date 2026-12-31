import secrets
from datetime import datetime

from ...data.datasources.task_datasource import (
    TaskDatasource,
    TaskDto,
    TaskFieldDatasource,
)
from ...entities.task import Task, TaskField
from ...repositories.task_repository import TaskRepository

"""
    Repositorio de tareas local

    Utilizan los datasources(interfaces) pero no saben que implementación se está usando
    podría trabajar con varios datasources diferentes, en este caso se usa para
    obtener los datos de la base de datos

    Se llama a super para comprobar los tipos de datos

    task_from_dto es usado como mapper para tranformar un dto en la entidad
"""
class LocalTaskRepository(TaskRepository):
    def __init__(self, datasource: TaskDatasource):
        self._datasource = datasource

    def get_datasource(self) -> TaskDatasource:
        return self._datasource

    def set_datasource(self, datasource: TaskDatasource):
        super().set_datasource()
        self._datasource = datasource

    def add(
        self,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
    ) -> Task | None:
        """
            agrega un registro a la base de datos,
            se genera un id comun dando igual el origen de datos
        """
        super().add(title=title, content=content, completed=completed)
        task = self._datasource.insert(
            id=LocalTaskRepository.generate_id(),
            title=title,
            content=content,
            completed=completed,
        )
        if task is not None:
            return LocalTaskRepository.task_from_dto(task)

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
            return LocalTaskRepository.task_from_dto(task)

    def remove(self, id: str) -> Task | None:
        super().remove(id=id)
        task = self._datasource.delete(id)
        if task is not None:
            return LocalTaskRepository.task_from_dto(task)

    def get_all(
        self,
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> tuple[Task]:
        super().get_all(sortedBy=sortedBy, asc=asc)
        # usando compresiones de tuplas, y usando el operador ** para desempaquetar un diccionario
        # tambien casteo el string en el tipo enumerado, asc es un booleano,
        # aunque se podría hacer un enumerado si se prevee más tipos como lo he hecho en el servicio
        return tuple(
            Task(**task.to_dict())
            for task in self._datasource.select_all(
                sortedBy=TaskFieldDatasource(sortedBy), asc=asc
            )
        )

    def get(
        self,
        id: str,
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> Task | None:
        """
            obtiene una tarea concreta
        """
        super().get(id=id, sortedBy=sortedBy, asc=asc)
        task = self._datasource.select(
            id=id, sortedBy=TaskFieldDatasource(sortedBy), asc=asc
        )
        if task is not None:
            return LocalTaskRepository.task_from_dto(task)

    def get_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskField = TaskField.MODIFIED,
        asc: bool = False,
    ) -> tuple[Task] | None:
        """
            obtiene una o varias tareas correspondientes a los ids
            si no hay ninguno devuelve None
        """
        super().get_many(ids=ids, sortedBy=sortedBy, asc=asc)
        tasks = self._datasource.select_many(
            ids=ids, sortedBy=TaskFieldDatasource(sortedBy), asc=asc
        )
        if tasks:
            return tuple(LocalTaskRepository.task_from_dto(task) for task in tasks)

    @staticmethod
    def task_from_dto(task: TaskDto) -> Task:
        return Task(**task.to_dict())

    # genera un token seguro para la url, no todos los caracteres son permitidos
    # aunque 6 no es mucho, para hacer pruebas llega, permite millones de ids en base64
    @staticmethod
    def generate_id() -> int:
        return secrets.token_urlsafe(6)
