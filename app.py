import os
from datetime import UTC, datetime

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session, url_for
from flask_babel import Babel

from core.entities.task import TaskField
from core.startup.app_startup import task_service


def get_properties(obj):
    return {
        name: getattr(obj, name)
        for name in dir(obj)
        if isinstance(getattr(type(obj), name, None), property)
    }


def get_fields(cls):
    return [name for name in dir(cls) if isinstance(getattr(cls, name), property)]


def get_locale():
    return (
        session.get('language')
        or request.accept_languages.best_match(['es', 'gl'])
        or 'es'
    )

# carga las variables de entorno
load_dotenv()

# Crear la aplicación, pasándole el nombre de módulo, que es app
# flash lo usará para importar este módulo al crear la aplicación flask
app = Flask(__name__)

# usamos la variable de entorno para la clave secreta con la que se firma las sesiones
# los datos no van cifrados, sólo firmados y se guardan en el navegador cliente
# si se quiere usar esta aplicación crea el fichero .env y crea esta clave dentro del mismo
#     APP_SECRET_KEY=pon aqui tu clave sin comillas
app.secret_key = os.environ["APP_SECRET_KEY"]

# configuramos babel con los idiomas soportados
babel = Babel(app, locale_selector=get_locale)

# si queremos que en las plantillas jinja se puedan usar ciertas funciones globales
app.jinja_env.globals['get_properties'] = get_properties
app.jinja_env.globals['get_fields'] = get_fields


# vamos a crear la ruta raíz, si sólo escribimos el dominio o ip del servidor
# estos se llama decorador, es una función que se le pasa otra función, como un closure
@app.route('/', methods=['GET', 'POST'])
def root():
    # ts = task_service()
    params = dict(request.form)
    if 'language' in params:
        session['language'] = params.get('language').lower()
    elif 'action' in params:
        action = params.get('action')
        match params.get('action'):
            case 'add-task':
                return add_task()
            case 'sorted-by' | 'sorted-how':
                return tasks(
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
    return tasks()


@app.route('/tasks/<action>/<param>', methods=['GET', 'POST'])
def tasks(action: str = '', param: str = ''):
    action = action.lower()
    ts = task_service()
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
    ts = task_service()
    params = dict(request.form)
    title = params.get('task-title') or ''
    content = params.get('task-content') or ''
    completed = params.get('task-completed')
    completed = datetime.fromisoformat(completed) if completed else None
    ts.add(title=title, content=content, completed=completed)

    return redirect(url_for('root'))


@app.route('/<string:action>/<string:id>', methods=['POST', 'GET'])
def run_action_task(id: str, action: str):
    action = action.lower()
    ts = task_service()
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
            ts = task_service()
            ts.remove(id)

    return redirect(url_for('root'))


# así sabemos que lo estamos ejecutando como un script y no importándolo
if __name__ == '__main__':
    # app_config.overwrite_database = True
    # ts = task_service()
    # print(ts.add('titulo', 'Esto es una prueba'))
    # print('\n'.join([f'{t}' for t in ts.list_all()]))
    # print(ts.remove('htzdC_pq'))
    # print(ts.get('TaDLZ4gw'))

    # ejecutamos la aplicación y el servidor web
    # por defecto es http://localhost:5000
    app.run(debug=True)
