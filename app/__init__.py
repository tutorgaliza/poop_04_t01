import inspect
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, session

from core.bootstrap.databases_bootstrap import sqlite_init

from .config import Config
from .extensions import app_config

"""
Se podría crear un archivo a parte: app.py
y desde aqui importarlo y exportarlo de nuevo

Esto es la configuración concreta de una instancia de la aplicación
- Configuraciones de instancia: base de datos, tema, idiomas, rutas, variables de entorno
- Inicializaciones y registros de instancia: Bases de datos, Flask, rutas
"""


# recupera los campos de una clase
def get_property_names(cls: type) -> list[str]:
    return [
        name
        for name, member in inspect.getmembers_static(cls)
        if isinstance(member, property)
        and member.fget is not None
    ]



# recupera las propiedades de un objeto: nombre y valor
def get_properties(obj: object) -> dict:
    return {
        name: getattr(obj, name)
        for name in get_property_names(type(obj))
    }


# creamos la app, aquí le pasamos la configuración, simula la inyección y puedes
# cambiar la app sin tocar el código base, desde el main.py o run.py
def create_app(config: Config = app_config) -> Flask:
    # carga las variables de entorno
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(env_path)

    # Crear la aplicación, pasándole el nombre de módulo, que es app
    # flash lo usará para importar este módulo al crear la aplicación flask
    app = Flask(__name__)

    # creamos el directorio instance si no existe
    # Creación del directorio instance
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    config.db.database_path = os.path.join(app.instance_path, 'todo.db')

    # inicializamos la base de datos, construimos la base de datos y tablas
    sqlite_init(config.db.database_path)

    # se puede usar una clase config y pasarsela a la configuracion de flask
    # con el método from_object(atributos en mayúsculas) o from_map
    # pero yo he preferido tiparla y usar enums, además ya la tenía creada

    # Configuración
    # app.config.from_object(config)

    # usamos la variable de entorno para la clave secreta con la que se firma las sesiones
    # los datos no van cifrados, sólo firmados y se guardan en el navegador cliente
    # si se quiere usar esta aplicación crea el fichero .env y crea esta clave dentro del mismo
    # para crear la secret key puedes usar el modulo secrets
    #     APP_SECRET_KEY=pon aqui tu clave sin comillas
    # app.secret_key = os.environ["APP_SECRET_KEY"]

    # voy a usar la función que ya proporciona flask para cargar variables de entorno
    # importante al cargarla en config les quita el prefijo
    app.config.from_prefixed_env(prefix='APP')


    # funciones globales que se pueden usar en las plantillas jinja,
    # ahora ya no hacen falta pero dejo el código para el estudio
    app.jinja_env.globals['get_properties'] = get_properties
    app.jinja_env.globals['get_fields'] = get_property_names

    # Inicialización de extensiones, evitando dependencias circulares
    # como es una app simple no vamos a utilzar blueprints para las rutas
    # recomiendo usar blueprints para categorizar las rutas
    # algo así se hace con features o domain en ciertas arquitecturas
    from .extensions import babel
    from .routes import register_routes
    babel.init_app(
        app,
        locale_selector=lambda: session.get('language') or app_config.default_language,
    )

    register_routes(app)
    # session['language'] = session.get('language') or app_config.default_language

    return app
