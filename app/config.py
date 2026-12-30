from dataclasses import asdict, dataclass, field

from core.config.db_config import DbConfig


@dataclass(slots=True)
class Config:
    # es importante usar default_Factory para que el decorador dataclass
    # cree una instancia diferente de db , hago algo parecido a self.db = DbConfig()
    db: DbConfig = field(default_factory=DbConfig)

    def to_dict(self) -> dict:
            asdict(self)