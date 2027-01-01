import inspect
from datetime import datetime
from enum import StrEnum
from typing import Self


class TaskDtoField(StrEnum):
    ID = 'id'
    TITLE = 'title'
    CONTENT = 'content'
    COMPLETED = 'completed'
    CREATED = 'created'
    MODIFIED = 'modified'

class TaskDto:
    def __init__(
        self,
        id='',
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
        created: datetime | None = None,
        modified: datetime | None = None,
    ):
        self.id = id
        self.title = title
        self.content = content
        self.completed = completed
        self.created = created
        self.modified = modified

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, val):
        if not isinstance(val, str):
            raise TypeError(f'El id debe ser una cadena. Error: {val}')
        self._id = val

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, val):
        if not isinstance(val, str):
            raise TypeError(f'El título debe ser una cadena. Error: {val}')
        self._title = val

    @property
    def content(self):
        return self._content

    @content.setter
    def content(self, val):
        if not isinstance(val, str):
            raise TypeError(f'El contenido debe ser una cadena. Error: {val}')
        self._content = val

    @property
    def completed(self):
        return self._completed

    @completed.setter
    def completed(self, val):
        if val is not None and not isinstance(val, (datetime, str)):
            raise TypeError(f'Completado debe ser una fecha-hora. Error: {val}')
        if val is not None and isinstance(val, str):
            val = datetime.fromisoformat(val)
        self._completed = val

    @property
    def created(self):
        return self._created

    @created.setter
    def created(self, val):
        if not isinstance(val, (datetime, str)):
            raise TypeError(f'Creado debe ser una fecha-hora. Error: {val}')
        if isinstance(val, str):
            val = datetime.fromisoformat(val)
        self._created = val

    @property
    def modified(self):
        return self._modified

    @modified.setter
    def modified(self, val):
        if not isinstance(val, (datetime, str)):
            raise TypeError(f'Modificado debe ser una fecha-hora. Error: {val}')
        if isinstance(val, str):
            val = datetime.fromisoformat(val)
        self._modified = val

    # utilizamos classmethod para que funcione bien con la herencia y resuelva bien su tipo
    @classmethod
    def fromDict(cls, val: dict) -> Self:
        return cls(**val)

    # esto incluye los atributos normales que sean públicos, demás de las propiedades getters
    def to_dict(self) -> dict:
        return {
            **{
                nombre: valor
                for nombre, valor in vars(self).items()
                if not nombre.startswith('_')
            },
            **{
                nombre: getattr(self, nombre)
                for nombre, miembro in inspect.getmembers_static(type(self))
                if isinstance(miembro, property) and miembro.fget is not None
            },
        }
