from flask import Flask, render_template
from flask_scss import Scss
from core.startup.app_startup import task_service

# Crear la aplicación, pasándole el nombre de módulo, que es app
# flash lo usará para importar este módulo al crear la aplicación flask
app = Flask(__name__)

# vamos a crear la ruta raíz, si sólo escribimos el dominio o ip del servidor
# estos se llama decorador, es una función que se le pasa otra función, como un closure
@app.route('/')
def root():
    return render_template('index.html')

# así sabemos que lo estamos ejecutando como un script y no importándolo
if __name__ == '__main__':

    # print(task_service.add('titulo', 'Esto es una prueba'))
    # print('\n'.join([f'{t}' for t in task_service.list_all()]))
    # print(task_service.remove('htzdC_pq'))
    # print(task_service.get('KUa8GGMp'))

    # ejecutamos la aplicación y el servidor web
    # por defecto es http://localhost:5000
    app.run(debug=True)