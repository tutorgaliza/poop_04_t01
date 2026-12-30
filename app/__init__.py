import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask

from core.bootstrap.app_bootstrap import sqlite_init

from .config import Config
from .extensions import app_config


def get_properties(obj):
    return {
        name: getattr(obj, name)
        for name in dir(obj)
        if isinstance(getattr(type(obj), name, None), property)
    }


def get_fields(cls):
    return [name for name in dir(cls) if isinstance(getattr(cls, name), property)]

# creamos la app, aquí le pasamos la configuración, simula la inyección y puedes
# cambiar la app sin tocar el código base, desde el main
def create_app(config: Config=app_config) -> Flask:

    # carga las variables de entorno, archivos que empiezan con un punto
    load_dotenv()

    # Crear la aplicación, pasándole el nombre de módulo, que es app
    # flash lo usará para importar este módulo al crear la aplicación flask
    app = Flask(__name__)

    # creamos el directorio instance si no existe
         # Creación del directorio instance
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    config.db.database_path = Path(app.instance_path) / 'todo.db'

    # inicializamos la base de datos
    sqlite_init(config.db.database_path)


    # se puede usar una clase config y pasarsela a la configuracion de flask
    # con el método from_object(atributos en mayúsculas) o from_map
    # pero yo he preferido tiparla y usar enums, además ya la tenía creada


     # Configuración
    # app.config.from_object(config)


    # usamos la variable de entorno para la clave secreta con la que se firma las sesiones
    # los datos no van cifrados, sólo firmados y se guardan en el navegador cliente
    # si se quiere usar esta aplicación crea el fichero .env y crea esta clave dentro del mismo
    #     APP_SECRET_KEY=pon aqui tu clave sin comillas
    # app.secret_key = os.environ["APP_SECRET_KEY"]

    # voy a usar la función que ya proporciona flask para cargar variables de entorno
    app.config.from_prefixed_env(prefix='APP')


    # si queremos que en las plantillas jinja se puedan usar ciertas funciones globales
    app.jinja_env.globals['get_properties'] = get_properties
    app.jinja_env.globals['get_fields'] = get_fields

    # Inicialización de extensiones, evitando dependencias circulares
    # como es una app simple no vamos a utilzar blueprints para las rutas
    from .extensions import babel
    from .routes import get_locale, register_routes

    babel.init_app(app, locale_selector=get_locale)


    register_routes(app)

    return app
