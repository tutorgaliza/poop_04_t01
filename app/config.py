from dataclasses import asdict, dataclass, field

from core.config.db_config import DbConfig


# usar dataclass tiene sus ventajas cuando quieres utilizar una clase para contener datos solamente
# cuidado si esos datos son listas o diccionarios y quieres copiarlos o clonarlos
# es útil para las clases de configuración
@dataclass(slots=True)
class Config:
    # es importante usar default_Factory para que el decorador dataclass
    # cree una instancia diferente de db , hago algo parecido a self.db = DbConfig()
    db: DbConfig = field(default_factory=DbConfig)

    def to_dict(self) -> dict:
        # es muy útil porque va recursivamente transformando todo en diccionarios y listas
        # con copia profunda
        asdict(self)
