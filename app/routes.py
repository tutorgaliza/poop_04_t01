from contextlib import closing
from datetime import UTC, datetime

from flask import Flask, redirect, render_template, request, session, url_for

from core.bootstrap.databases_bootstrap import create_connection
from core.entities.task import TaskField

from .extensions import app_config
from .extensions import task_service as ts

"""
    Definición de rutas, configuración básica, no se usa blueprints en este ejemplo

"""


def register_routes(app: Flask):

    # vamos a crear la ruta raíz (si sólo escribimos el dominio o ip del servidor)
    # app.route es un decorador, que es una función que se le pasa otra función, como un closure
    @app.route('/', methods=['GET', 'POST'])
    def root():
        # si recibimos acciones por el formulario
        params = dict(request.form)
        if 'language' in params:
            return translate(params['language'].lower())
        elif 'action' in params:
            action = params['action']
            match action:
                case 'add-task':
                    return add_task()
                case 'sorted-by' | 'sorted-how':
                    return list_tasks(
                        action=action,
                        param=params.get(action),
                    )
                # url_for recibe el nombre de la función asociada a la ruta
                # se le pueden pasar los parametros y el exceso se convierten
                # a argumentos en la querystring de la url
                # la contra de usar el redirect que hace otra petición http
                # a favor que cambia la url y el contexto
                # return redirect(url_for('remove_task', id=id))

                # no hago redirect porque lo van a hacer
                # las funciones(rutas) asociadas si hace falta
                # sino es una accion predefinida anteriormente será un
                # que trabaje contra una tarea en concreto y tendrá su id
                case _:
                    if 'task-id' in params:
                        id = params['task-id']
                        return run_action_task(id=id, action=action)
        # muestra la vista
        return list_tasks()

    # estable el idioma de la página
    @app.route('/<string:language>', methods=['POST', 'GET'])
    def translate(language: str):
        language = language.lower()
        if language in app_config.languages:
            session['language'] = language

        return redirect(url_for('root'))

    # para mostrar la lista de tareas, se pueden ordenar
    # esta no tiene redirección, está hecho adrede por si alguien está
    # usando get y la url, se puede copiar y pasársela a alguien
    @app.route('/list-tasks/<action>/<param>', methods=['GET', 'POST'])
    def list_tasks(action: str|None = None, param: str|None = None):
        if not 'sorted-how' in session:
            session['sorted-how'] = 'desc'
        if not 'sorted-by' in session:
            session['sorted-by'] = 'created'
        if action is not None and param is not None:
            action = action.lower()
            match action:
                case 'sorted-how':
                    if param.lower() in ('asc', 'desc'):
                        session['sorted-how'] = param
                case 'sorted-by':
                    if param.lower() in tuple(map(str, TaskField)):
                        session['sorted-by'] = param
        with closing(create_connection(db_config=app_config.db)) as conn:
            # tal como funcionan las rutas y sqlite en flask, crean un nuevo contexto
            # hay que crear otra conexión a la base de datos y actualizar la conexion
            # que está asociada al servicio de manera indirecta a través del datasource
            ts.refresh(conn, db_config=app_config.db)
            return render_template(
                'index.html',
                tasks=ts.get_all(
                    sortedBy=TaskField(session['sorted-by']),
                    sortedHow=session['sorted-how'],
                ),
                task_fields=tuple(map(str, TaskField)),
                language=session.get('language') or app_config.default_language,
                sorted_by=session['sorted-by'],
                sorted_how=session['sorted-how'],
            )

    # agrega una tarea, si usas getter no te deja establecer los valores
    # podría dejar establecer el título, pero no tenía mucho sentido el contenido
    # que podía ser largo, pero poder se puede aunque no recomiendan usar get para eso
    @app.route('/add-task', methods=['GET', 'POST'])
    # def add_task(title: str='', content: str='', completed: datetime | None = None):
    def add_task():
        params = dict(request.form)
        title = params.get('task-title') or ''
        content = params.get('task-content') or ''
        completed = params.get('task-completed')
        # decidí usar completed como fecha a la que se completó la tarea
        # me deja versatilidad para tratarlo como booleano en la tarjeta de la tarea
        # en sqlite lo guarda como cadena así que para que funcione en todos los tipos
        # de bases de datos use este método y no lo aconsejable que es el objeto datetime
        completed = datetime.fromisoformat(completed) if completed else None

        with closing(create_connection(db_config=app_config.db)) as conn:
            ts.refresh(conn, db_config=app_config.db)
            ts.add(title=title, content=content, completed=completed)

        return redirect(url_for('root'))

    # las acciones hechas contra una tarea en concreto
    @app.route('/<string:action>/<string:id>', methods=['POST', 'GET'])
    def run_action_task(id: str, action: str):
        action = action.lower()

        with closing(create_connection(db_config=app_config.db)) as conn:
            ts.refresh(conn, db_config=app_config.db)
            match action:
                case 'edit-task':
                    # esto permite pasar esa url directamente
                    # al navegador sin que haya redirección
                    # de este modo el javascript podrá hacer la animación
                    # y abrir la tarea determinada, ya que sus funciones
                    #  usan la url y history
                    return root()
                case 'update-task':
                    params = dict(request.form)
                    if 'task-id' in params:
                        id = params['task-id']
                        title = params.get('task-title') or ''
                        content = params.get('task-content') or ''
                        completed = params.get('task-completed')
                        # Los formularios envían los valores de los campos como texto
                        completed = (
                            datetime.fromisoformat(completed)
                            if completed is not None and completed.lower() != 'none'
                            else None
                        )
                        # por ahora actualiza siempre la tarjeta, habría que comprobar
                        # con una función hash que el contenido y título han cambiado
                        # para así no actualizar siempre la fecha de modificación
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
                    ts.remove(id)

        return redirect(url_for('root'))