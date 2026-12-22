from flask import Flask, render_template, request, redirect
from flask_scss import Scss
from core.startup.app_startup import task_service
from core.config.app_config import app_config

# Crear la aplicación, pasándole el nombre de módulo, que es app
# flash lo usará para importar este módulo al crear la aplicación flask
app = Flask(__name__)
# Scss(app)

# vamos a crear la ruta raíz, si sólo escribimos el dominio o ip del servidor
# estos se llama decorador, es una función que se le pasa otra función, como un closure
@app.route('/', methods=['GET', 'POST'])
def root():
    ts = task_service()
    if request.method == 'POST':
        title = request.form['task-title']
        ts.add(title=title)
        return redirect("/")
    # elif request.method == 'GET':...
        # tasks = ts.list_all()
    # muestra la vista
    return render_template('index.html', tasks = ts.list_all())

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