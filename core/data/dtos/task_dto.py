from typing import Self
import inspect

class TaskDto:
    def __init__(self, id="", title: str = "", content: str = ""):
        self.id = id
        self.title = title
        self.content = content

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
                if not nombre.startswith("_")
            },
            **{
                nombre: getattr(self, nombre)
                for nombre, miembro in inspect.getmembers_static(type(self))
                if isinstance(miembro, property) and miembro.fget is not None
            }
        }