from datetime import UTC, datetime
from sqlite3 import Connection, Row

from ...datasources.task_datasource import TaskDatasource, TaskDtoField
from ...dtos.task_dto import TaskDto

"""
    Implementación del task_datasource para sqlite3
"""
# IMPORTANTE:
# en consultas se pueden utilizar ? pasa sustituir valores
# pero no nombres de columna o tablas o palabras clave por uso f-strings
class SqliteTaskDatasource(TaskDatasource):
    table_name = 'tasks'

    def get_connection(self) -> Connection:
        return self._client

    def set_connection(self, connection: Connection) :
        if not isinstance(connection, Connection):
            raise TypeError(f'connection: {connection} debe un objeto sqlite3.Connection')
        self._client = connection
         # prefiero controlar cuando hacer commit y cuando empiezan las transacciones
        self._client.autocommit = False
        # permite acceder por nombre de columna, además de posición
        self._client.row_factory = Row

    def __init__(self, client: Connection | None = None):
        if client:
            self.set_connection(client)


    def create_table(self, overwrite: bool = False) -> bool:
        super().create_table(overwrite=overwrite)
        # como usamos autocommit a False, usar with conlleva varias ventajas
        # primero hace autocommit al final de las sentencias, todo va en la misma transacción
        # si hay un error hace un rollback de la transacción, por tanto menos código
        with self._client:
            if overwrite:
                self._client.execute(
                    f'DROP TABLE IF EXISTS {SqliteTaskDatasource.table_name}'
                )
            self._client.execute(
                f"""
                    CREATE TABLE IF NOT EXISTS {SqliteTaskDatasource.table_name} (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    completed TEXT NULL,
                    created TEXT NOT NULL,
                    modified TEXT NOT NULL
                )
            """,
            )
        return True

    def insert(
        self,
        id: str,
        title: str | None = '',
        content: str | None = '',
        completed: datetime | None = None,
        created: datetime | None = None,
        modified: datetime | None = None,
    ) -> TaskDto | None:
        # se recomienda instanciar now pasándole la zona horaria
        # UTC - abreviatura de timezone.utc
        now = datetime.now(UTC)
        if not created:
            created = now
        if not modified:
            modified = now
        if title is None:
            title = ''
        if content is None:
            content = ''
        super().insert(
            id=id,
            title=title,
            content=content,
            completed=completed,
            created=created,
            modified=modified,
        )
        # uso with para que se comitee al finalizar el bloque y no antes
        # además usa rollback ante una excepción

        # RETURNING * hace que al ejecutarse un insert devuelva toda la fila insertada
        # y con fetchone la recuperamos, para devolverla convertida a TaskDto
        with self._client:
            row = self._client.execute(
                f"""
                    INSERT INTO {SqliteTaskDatasource.table_name}
                    (id, title, content, completed, created, modified)
                    VALUES (?, ?, ?, ?, ?, ?)
                    RETURNING *
                """,
                (
                    id,
                    title,
                    content,
                    completed.isoformat() if bool(completed) else None,
                    created.isoformat(),
                    modified.isoformat(),
                ),
            ).fetchone()
        return TaskDto(**row) if row is not None else None

    def update(
        self,
        id: str,
        title: str | None = '',
        content: str | None = '',
        completed: datetime | None = None,
        modified: datetime | None = None,
    ) -> TaskDto | None:
        now = datetime.now(UTC)
        if not id:
            raise ValueError('El id no puede estar vacío')
        if not modified:
            modified = now
        if title is None:
                    title = ''
        if content is None:
            content = ''
        super().update(
            id=id, title=title, content=content, completed=completed, modified=modified
        )
        with self._client:
            row = self._client.execute(
                f"""
                    UPDATE {SqliteTaskDatasource.table_name}
                    SET title=?, content=?,completed=?,modified=?
                    WHERE id=?
                    RETURNING *
                """,
                (
                    title,
                    content,
                    completed.isoformat() if bool(completed) else None,
                    modified.isoformat(),
                    id,
                ),
            ).fetchone()
        return TaskDto(**row) if row is not None else None

    def delete(self, id: str) -> TaskDto | None:
        if not id:
            raise ValueError('El id no debe estar vacio')
        super().delete(id=id)
        with self._client:
            row = self._client.execute(
                f"""
                    DELETE FROM {SqliteTaskDatasource.table_name}
                    WHERE id = ?
                    RETURNING *
                """,
                (id,),
            ).fetchone()

        return TaskDto(**row) if row is not None else None

    def select_many(
        self,
        ids: str | tuple[str],
        sortedBy: TaskDtoField = TaskDtoField.MODIFIED,
        asc: bool = False,
    ) -> tuple[TaskDto, ...] | None:
        if not ids:
            raise ValueError('El id no debe estar vacio')
        super().select_many(ids=ids, sortedBy=sortedBy, asc=asc)
        # como id acepta tanto un str como una tupla pero la instrucción
        # sql es realmente un string, concatenamos los ids en un string
        ids = f'{','.join(ids) if isinstance(ids, tuple) else ids}'

        with self._client:
            rows = self._client.execute(
                f"""
                    SELECT * FROM {SqliteTaskDatasource.table_name}
                    WHERE id IN (?)
                    ORDER BY {sortedBy} {'ASC' if asc else 'DESC'}
                """,
                (ids,)
            ).fetchmany(size=len(ids))

        return tuple(TaskDto(**row) for row in rows) if rows else None

    def select(
        self,
        id: str,
    ) -> TaskDto | None:
        if not id:
            raise ValueError('El id no debe estar vacio')
        super().select(id=id)
        row = self.select_many(ids=(id,))
        return row[0] if row is not None else None

    def select_all(
        self,
        sortedBy: TaskDtoField = TaskDtoField.MODIFIED,
        asc: bool = False,
    ) -> tuple[TaskDto, ...]:
        super().select_all(sortedBy=sortedBy, asc=asc)
        with self._client:
            rows = self._client.execute(
                f"""select * from {SqliteTaskDatasource.table_name}
                    ORDER BY {sortedBy} {'ASC' if asc else 'DESC'}
                """,
            ).fetchall()
        return tuple(TaskDto(**row) for row in rows)
