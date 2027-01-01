import inspect
from datetime import datetime
from enum import StrEnum

"""
    La entidad Tarea
"""
class TaskField(StrEnum):
    ID = 'id'
    TITLE = 'title'
    CONTENT = 'content'
    COMPLETED = 'completed'
    CREATED = 'created'
    MODIFIED = 'modified'

class Task:
    def __init__(
        self,
        id: str,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
        created: datetime | None = None,
        modified: datetime | None = None,
    ):
        self._id = id
        self.title = title
        self.content = content
        self.completed = completed
        self.created = created
        self.modified = modified

    @property
    def id(self):
        return self._id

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
            raise TypeError(f'El título debe ser una cadena. Error: {val}')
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

    # Retorna los atributos, propiedades y campos estáticos
    def to_dict(self) -> dict:
        return {
            **{
                nombre: valor
                # vars devuelve los atributos de la clase, aquí desechamos los privados
                for nombre, valor in vars(self).items()
                if not nombre.startswith('_')
            },
            **{
                nombre: getattr(self, nombre)
                # conseguimos los miembros estáticos de la propia clase a la que pertenece el objeto
                # así podremos mirar cuales son propiedadesy poseen getter
                for nombre, miembro in inspect.getmembers_static(type(self))
                if isinstance(miembro, property) and miembro.fget is not None
            },
        }

    def __str__(self):
        return str(self.to_dict())
