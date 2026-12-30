from contextlib import closing
from datetime import UTC, datetime

from flask import Flask, redirect, render_template, request, session, url_for

from core.bootstrap.databases_bootstrap import create_connection
from core.entities.task import TaskField

from .extensions import app_config
from .extensions import task_service as ts


def get_locale():
    return (
        session.get('language')
        or request.accept_languages.best_match(['es', 'gl'])
        or 'es'
    )

def register_routes(app: Flask):
    # vamos a crear la ruta raíz, si sólo escribimos el dominio o ip del servidor
    # estos se llama decorador, es una función que se le pasa otra función, como un closure
    @app.route('/', methods=['GET', 'POST'])
    def root():
        params = dict(request.form)
        if 'language' in params:
            session['language'] = params.get('language').lower()
        elif 'action' in params:
            action = params.get('action')
            match params.get('action'):
                case 'add-task':
                    return add_task()
                case 'sorted-by' | 'sorted-how':
                    return list_tasks(
                        action=action,
                        param=params.get(action),
                    )
                # case 'remove-task':
                #     id = params.get('task-id')
                # url_for recibe el nombre de la función asociada a la ruta
                # se le pueden pasar los parametros y el exceso se convierten
                # a argumentos en la querystring de la url
                # la contra de usar el redirect que hace otra petición http
                # a favor que cambia la url y el contexto
                # return redirect(url_for('remove_task', id=id))

                # escojo esta opción porque al final se vuelve a la página principal otra vez
                # return remove_task(id)
                case _:
                    id = params.get('task-id')
                    return run_action_task(id=id, action=action)
        # muestra la vista
        return list_tasks()


    @app.route('/list-tasks/<action>/<param>', methods=['GET', 'POST'])
    def list_tasks(action: str = '', param: str = ''):
        action = action.lower()
        # ts = task_service()
        if not 'sorted-how' in session:
            session['sorted-how'] = 'desc'
        if not 'sorted-by' in session:
            session['sorted-by'] = 'created'
        match action:
            case 'sorted-how':
                if param.lower() in ('asc', 'desc'):
                    session['sorted-how'] = param
            case 'sorted-by':
                if param.lower() in tuple(map(str, TaskField)):
                    session['sorted-by'] = param
        with closing(create_connection(db_config=app_config.db)) as conn:
            # ts = create_task_service(db_conn=conn, db_config=app_config.db)
            ts.refresh(conn, db_config=app_config.db)
            return render_template(
                'index.html',
                tasks=ts.get_all(
                    sortedBy=TaskField(session.get('sorted-by')),
                    sortedHow=session.get('sorted-how'),
                ),
                task_fields=tuple(map(str, TaskField)),
                language=get_locale(),
                sorted_by=session.get('sorted-by'),
                sorted_how=session.get('sorted-how'),
            )


    @app.route('/add-task', methods=['GET', 'POST'])
    # def add_task(title: str='', content: str='', completed: datetime | None = None):
    def add_task():
        params = dict(request.form)
        title = params.get('task-title') or ''
        content = params.get('task-content') or ''
        completed = params.get('task-completed')
        completed = datetime.fromisoformat(completed) if completed else None

        with closing(create_connection(db_config=app_config.db)) as conn:
            # ts = create_task_service(conn, db_config=app_config.db)
            ts.refresh(conn, db_config=app_config.db)
            ts.add(title=title, content=content, completed=completed)

        return redirect(url_for('root'))


    @app.route('/<string:action>/<string:id>', methods=['POST', 'GET'])
    def run_action_task(id: str, action: str):
        action = action.lower()

        with closing(create_connection(db_config=app_config.db)) as conn:
            # ts = create_task_service(conn, db_config=app_config.db)
            ts.refresh(conn, db_config=app_config.db)
            match action:
                case 'edit-task':
                    # esto permite pasar esa url directamente al navegador sin que haya redirección
                    # de este modo el javascript podrá hacer la animación y abrir la tarea determinada
                    return root()
                case 'update-task':
                    params = dict(request.form)
                    id = params.get('task-id')
                    title = params.get('task-title') or ''
                    content = params.get('task-content') or ''
                    completed = params.get('task-completed')
                    completed = (
                        datetime.fromisoformat(completed)
                        if completed is not None and completed.lower() != 'none'
                        else None
                    )
                    ts.update(id=id, title=title, content=content, completed=completed)
                case 'complete-task' | 'resume-task':
                    task = ts.get(id)
                    if task is not None:
                        completed = datetime.now(UTC) if action == 'complete-task' else None
                        ts.update(
                            id=id, title=task.title, content=task.content, completed=completed
                        )
                case 'restore-task':
                    ...
                case 'remove-task':
                    # ts = task_service()
                    ts.remove(id)

        return redirect(url_for('root'))