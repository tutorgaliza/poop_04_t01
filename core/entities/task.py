import inspect

class Task:
    def __init__(self, id: str, title: str = "", content: str = ""):
        self._id = id
        self.title = title
        self.content = content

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

    def __str__(self):
        return str(self.to_dict())
