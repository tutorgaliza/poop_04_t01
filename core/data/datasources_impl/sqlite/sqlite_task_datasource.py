from sqlite3 import Connection, Row, Cursor, Error
import secrets
from datetime import datetime, UTC

from ...datasources.task_datasource import TaskDatasource
from ...dtos.task_dto import TaskDto


class SqliteTaskDatasource(TaskDatasource):
    table_name = 'tasks'

    def __init__(self, client: Connection):
        self._client = client
        # prefiero controlar cuando hacer commit y cuando empiezan las transacciones
        self._client.autocommit = False
        # permite acceder por nombre de columna, además de posición
        self._client.row_factory = Row

    def create_table(self, overwrite: bool = False):
        # como usamos autocommit a False, usar with conlleva varias ventajas
        # primero hace autocommit al final de las sentencias, todo va en la misma transacción
        # si hay un error hace un rollback de la transacción, por tanto menos código
        with self._client:
            if overwrite:
                self._client.execute(
                    f'DROP TABLE IF EXISTS {SqliteTaskDatasource.table_name}'
                )
            self._client.execute(f"""
                CREATE TABLE IF NOT EXISTS {SqliteTaskDatasource.table_name} (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    completed TEXT NULL,
                    created TEXT NOT NULL,
                    modified TEXT NOT NULL
                )
            """)

    def insert(
        self,
        id: str = '',
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
        created: datetime | None = None,
        modified: datetime | None = None,
    ) -> TaskDto | None:
        now = datetime.now(UTC)
        if not id:
            id = SqliteTaskDatasource.generate_id()
        if not created:
            created = now
        if not modified:
            modified = now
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
        # print(row['completed'])
        return TaskDto(**row) if row is not None else None
        # return TaskDto.fromDict(row)

    def update(
        self,
        id: str,
        title: str = '',
        content: str = '',
        completed: datetime | None = None,
        modified: datetime | None = None,
    ) -> TaskDto | None:
        now = datetime.now(UTC)
        if not id:
            raise ValueError('El id no puede estar vacío')
        if not modified:
            modified = now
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

    def select(self, id: str) -> TaskDto | None:
        if not id:
            raise ValueError('El id no debe estar vacio')
        with self._client:
            row = self._client.execute(
                f"""
                    SELECT * FROM {SqliteTaskDatasource.table_name}
                    WHERE id = ?
                """,
                (id,),
            ).fetchone()

        return TaskDto(**row) if row is not None else None

    def select_all(self) -> list[TaskDto]:
        with self._client:
            rows = self._client.execute(
                f'select * from {SqliteTaskDatasource.table_name}'
            ).fetchall()
        return [TaskDto(**row) for row in rows]

    @staticmethod
    def generate_id() -> int:
        return secrets.token_urlsafe(6)
