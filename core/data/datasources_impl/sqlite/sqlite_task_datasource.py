from sqlite3 import Connection, Row, Cursor, Error
import secrets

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
                    content TEXT NOT NULL
                )
            """)

    # def create_table(self, overwrite: bool = False):
    #     # iniciamos la trasacción para que un error en create no me recupere la tabla anterior
    #     try:
    #         if overwrite:
    #             self._client.execute(f"DROP TABLE IF EXISTS {SqliteTaskDatasource.table_name}")
    #         self._client.execute(f"""
    #             CREATE TABLE IF NOT EXISTS {SqliteTaskDatasource.table_name} (
    #                 id TEXT PRIMARY KEY,
    #                 title TEXT NOT NULL,
    #                 content TEXT NOT NULL
    #             )
    #         """)
    #         self._client.commit()
    #     except Error:
    #         self._client.rollback()
    #         raise

    # def insert(self, id: str, title: str, content: str) -> TaskDto | None:
    #     if not id:
    #         raise ValueError('El id no debe estar vacio')
    #     try:
    #         row = self._client.execute(
    #             f'INSERT INTO {SqliteTaskDatasource.table_name} (id, title, content) VALUES (?, ?, ?)',
    #             (id, title, content),
    #         ).fetchone()
    #         self._client.commit()
    #         if row is not None:
    #             return TaskDto(**row)
    #     except Error:
    #         self._client.rollback()
    #         raise
    #     # return TaskDto.fromDict(row)
    def insert(self, id: str="", title: str="", content: str="") -> TaskDto | None:
        if not id:
            id = SqliteTaskDatasource.generate_id()
        with self._client:
            row = self._client.execute(
                f"""
                    INSERT INTO {SqliteTaskDatasource.table_name}
                    (id, title, content)
                    VALUES (?, ?, ?)
                    RETURNING *
                """,
                (id, title, content),
            ).fetchone()

        return TaskDto(**row) if row is not None else None
            # return TaskDto.fromDict(row)

    def delete(self, id:str) -> TaskDto | None:
        if not id:
            raise ValueError('El id no debe estar vacio')
        with self._client:
            row = self._client.execute(
                f"""
                    DELETE FROM {SqliteTaskDatasource.table_name}
                    WHERE id = ?
                    RETURNING *
                """,
                (id,)
            ).fetchone()

        return TaskDto(**row) if row is not None else None

    def select(self, id:str) -> TaskDto | None:
        if not id:
            raise ValueError('El id no debe estar vacio')
        with self._client:
            row = self._client.execute(
                f"""
                    SELECT * FROM {SqliteTaskDatasource.table_name}
                    WHERE id = ?
                """,
                (id,)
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
