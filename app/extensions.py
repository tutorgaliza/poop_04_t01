from flask_babel import Babel

from core.bootstrap.services_bootstrap import create_task_service

from .config import Config

# creamos las instancias compartidas, singletons
# las podemos configurar después al inicalizar la app
# aunque siempre suele haber una configuración por defecto
babel  = Babel()

app_config = Config()

task_service = create_task_service(app_config.db)
