from app import create_app

# así sabemos que lo estamos ejecutando como un script y no importándolo
if __name__ == '__main__':
    app = create_app()
    # config_babel(app)
    # app_config.overwrite_database = True
    # ts = task_service()
    # print(ts.add('titulo', 'Esto es una prueba'))
    # print('\n'.join([f'{t}' for t in ts.list_all()]))
    # print(ts.remove('htzdC_pq'))
    # print(ts.get('TaDLZ4gw'))

    # ejecutamos la aplicación y el servidor web
    # por defecto es http://localhost:5000
    app.run(debug=True)
