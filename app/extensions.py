from flask_babel import Babel

from .config import Config

# creamos las instancias compartidas, singletons
# las podemos configurar configurar desde la app
# aunque siempre suele haber una configuración por defecto
babel  = Babel()

app_config = Config()
