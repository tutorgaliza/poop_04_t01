from app import create_app

app = create_app()

# así sabemos que lo estamos ejecutando como un script y no importándolo
if __name__ == '__main__':
    # ejecutamos la aplicación y el servidor web
    # por defecto es http://localhost:5000
    app.run(debug=True)