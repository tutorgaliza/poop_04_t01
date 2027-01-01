# poop_04_t01 - TO-DO APP

Tarea final para el módulo de programación orientada a objetos de python - Aplicación ToDo

**Importante**: Es una aplicación hecha sin agentes IA con el propósito de aprender a utilizar el framework Flask, por tanto, si alguien quiere utilizarla para algo serio, espero que no, se recomienda encarecidamente que se use una IA para analizar el proyecto buscando problemas de seguridad, vulnerabilidad y mejora de rendimiento, y así adaptarlo a sus necesidades.

**Consideraciones**: Para que pueda ser evaluada, los comentarios del proyecto irán en español, pero igual en futuras implementaciones los haré traducir al inglés. En cambio los comentarios del proyecto github irán en inglés.

## Ejemplo Real
[todo-app en pythonanywhere](https://tutorgaliza.pythonanywhere.com/)

## Descripción

Es una aplicación básica de un To-Do, es decir, un listado de tareas a realizar y poder ver cuales has completado o realizado y cuales no.

Se ha utilizado el microframework Flak con el lenguaje de programación python versión 3

## Resumen de herramientas, frameworks, bibliotecas y extensiones utilizadas
  **(detalladas al final de este documento):**

  * `uv` - Gestor de script, herramientas y dependencias de proyectos python, escrito en rust y más rápido y completo que pip
  * `sass` - Preprocesador de CSS
  * `pybabel` - Extension de flask para automatizar traducciones a diferentes idiomas en una app flask
  * ***python-dotenv*** - biblioteca de Python que permite cargar variables de entorno definidas en un archivo .env.
  * ***flask*** - microframework web de código abierto para Python que permite desarrollar aplicaciones web, servicios web y API REST
  * **sqlite3** - es un módulo de la biblioteca estándar de Python que permite acceder a bases de datos SQLite.
  SQLite es un Sistema gestor de bases de datos relaciones, de código abierto y que usa el lenguaje SQL.

## Funcionalidades

  - Permite agregar tareas como tarjetas o notas. El título y contenido son opcionales, se pueden modificar después. En la base de datos no hay ningún problema pues está identificada por un *id*, que incluso vale para poder compartir un enlace personalizado que te llevaría a esa tarjeta concreta.
  Se puede pulsar la tecla enter para agregar una tarea desde la entrada del formulario

  - Permite entrar en el modo de edicción mediante GET y POST, pero se actualiza por POST. Si se pulsa fuera de la tarjeta por defecto guarda y actualiza la tarea en la base de datos, lo mismo si pulsas el botón de guardar. Si se pulsa el botón de la cruz (X) , sale sin guardar los cambios. En todos los casos vuelves a la página principal.
  Si se pulsa ESC la tarjeta se cierra y se guardan los datos

  - Permite eliminar una tareja por POST y GET, pasándole el *id*.

  - Permite ordenar las tareas por los campos o columnas de la base de datos de forma ascendente y descendente. Realmente no se hace a la vez, es una petición por cada una de las acciones.

  - Las tareas intentan colocarse de forma fluida buscando el mejor hueco donde puedan caber

  - Es responsive a diferentes tamaños. No se ha probado a diferentes resoluciones. Yo tengo monitor qhd. El usuario siempre puede cambiar el zoom del navegador

  - Permite cambiar entre varios idiomas mediante la biblioteca flask-babel y el uso del componente personalizado, que es un selector de idiomas, donde se visualiza la bandera y el locale

  - Los datos se guardan localmente en una base de datos (sqlite) asociada al servidor. No se registra en git porque es una base de datos asociada a la instancia de cada servidor. Va en la carpeta instances como recomienda flask

  - Se han usado sesiones, para lo cual hace falta la secret_key, que es la que firma los datos, pero no los cifra. Estos datos al usar la clase sessiones predeterminada de flask se guardan realmente localmente en el navegador cliente del usuario (en forma de cookie). Se puede comprobar pasándole la cadena codificada en base64 a cualquier IA. Lo interesante es que los datos van firmados, con lo cuál, cualquier cambio de los datos sin tener la clave secreta (ésta sí que está en el servidor) invalida la sesión y el servidor no la usa.

## Progreso

  - [X] Agregar tarea por POST, puedes incluir el título o contenido
  - [X] Agregar tarea vacía por GET
  - [X] Eliminar tarea por POST y GET
  - [X] Permite ordenar las tareas por los campos de forma ascendente y descendente
  - [X] Responsive en diferentes tamaños
  - [X] Soporte multidioma: (ES, GL, EN)
  - [X] Uso de una base de datos Sqlite (local) para persistencia de datos
  - [X] Uso de sesiones para guardar el idioma actual y los campos de ordenación
  - [ ] Comprobar diferentes resoluciones, aunque el usuario puede cambiar el zoom del navegador
  - [ ] Comprobar el pasar valores indebidos por post y get
  - [ ] Solo actualizar la tarea cuando realmente haya cambiado su contenido o título
  - [ ] Soporte multiusuario y autenticación, para futuras implementaciones
  - [ ] Utilización de blueprints, lo cual es aconsejable en un app con multiruta y features, quizás para futuras implementaciones

## Estructura

  Me he basado en ciertas arquitecturas que he visto en varios frameworks famosos, pero simplificándolo y adaptándolo a mi aplicación. Algunas ya las utilizo en mis propias aplicaciones aunque yo prefiero la arquitectura fat-client
  donde lo pesado, el renderizado, la visualización o procesos pesados corren en el cliente y lo único que se intercambian son los datos entre el cliente y servidor, ya sea en formato json, protobuffer y utilizando tecnologías como websockets, grpc, restful, json-rpc, etc
  Esto hace que mandar datos desde el servidor sea muy liviano y se intercambia pocos datos y recursos, más usando http3, muchas tecnologías lo usarán por debajo y el usuario no tendrá que hacer nada. Notarán que la www y servicios web irán mucho más rápido.
  Además me gustan más los frameworks o aplicaciones reactivas en las que el servidor puede iniciar peticiones al cliente, sin que este primero las solicite. O incluso interactuar sin tener que recargar toda la página solo que cambien las zonas que necesitan ser actualizadas. Al estilo ajax o con websockets

  Flask es WGSI, renderiza la página html en el servidor y es quién envía toda la página, al menos lo dinámico, de vuelta al cliente. La caché alivia bastante la carga.

  En la parte del backend o core tengo que decir que igual no hacía falta para una aplicación tan sencilla separarlo en tres capas como se suele hacer: orígenes de datos, repositorios y servicios (en otros frameworks usan usecases).
  La idea de tener estas tres capas es que el orígen de datos es el que se conecta realmente a la fuente de datos original, en este caso sqlite, y exporta su API mediante el uso de interfaces python. Luego quien usa este datasource es el repositorio de la aplicación que no tiene ni idea de que implementación concreta se está usando pues realmente usa la interfaz del datasource, eso hace que puedas utilizar la misma API aunque cambiemos de sistema gestor de base de datos, y evidentemente un repositorio podría usar varios tipos de datasources  a la vez. Este sería el intermediario entre los datasources y los servicios, además, el repositorio es el encargado de adaptar los dto a entidades(modelos) de la aplicación. Como en el caso de los orígenes de datos(datasources) los repositorios tienen sus propias implementaciones pero se exporta la interfaz. Por último, quedan los servicios que pueden usar uno o varios repositorios(sus interfaces), de nuevo, no tienen ni idea de la implementación concreta que está siendo usada. Esto hace que puedas usar un repositorio local, remoto , mocking o en caché y al servicio le da igual porque la API del repositorio es común. Los servicios y las entidades son lo que realmente utiliza nuestra aplicación, ésta no sabe nada de repositorios ni datasources, es transparente para ella. Los servicios, además, tienen la peculiaridad que suelen ser instancias singleton y pueden tener mantener un estado, es decir, almacenar variables con valores compartidos y que pueden cambiar. Además de reaccionar a cambios en la base de datos cuando tienes un tipo de framework más reactivo.

  ```text
  .
  ├── .venv/
  ├── app/
  │   ├── assets/
  │   │   └── scss/
  │   ├── static/
  │   │   ├── css/
  │   │   │   ├── components/
  │   │   │   │   ├── language_switch.css
  │   │   │   │   ├── switch.css
  │   │   │   │   ├── task_card.css
  │   │   │   │   ├── task_list.css
  │   │   │   │   └── toogle.css
  │   │   │   ├── base.css
  │   │   │   └── index.css
  │   │   └── js/
  │   │       ├── components/
  │   │       │   └── task_list.js
  │   │       └── index.js
  │   ├── templates/
  │   │   ├── componets/
  │   │   │   ├── language_switch.html
  │   │   │   ├── switch.html
  │   │   │   ├── task_card.html
  │   │   │   ├── task_list.html
  │   │   │   └── toogle.html
  │   │   ├── base.html
  │   │   └── index.html
  │   ├── translations/
  │   │   ├── en/
  │   │   │   └── LC_MESSAGES/
  │   │   │       ├── messages.mo
  │   │   │       └── messages.po
  │   │   ├── es/
  │   │   └── gl/
  │   ├── init.py
  │   ├── babel.cofg
  │   ├── config.py
  │   ├── extensions.py
  │   ├── messages.pot
  │   └── routes.py
  ├── core/
  │   ├── bootstrap/
  │   │   ├── databases_bootstrap.py
  │   │   ├── repositories_bootstrap.py
  │   │   └── services_bootstrap.py
  │   ├── config/
  │   │   └── db_config.py
  │   ├── datasources/
  │   │   ├── dtos/
  │   │   │   └── task_dto
  │   │   ├── impl/
  │   │   │   └── sqlite/
  │   │   │       └── sqlite_task_datasource.py
  │   │   └── task_datasource.py
  │   ├── entities/
  │   │   └── task.py
  │   ├── repositories/
  │   │   ├── impl/
  │   │   │   └── local/
  │   │   │       └── local_task_repository.py
  │   │   └── task_repository.py
  │   ├──
  │   └── services/
  │       └── task_service.py
  ├── instance/
  │   └── todo.db
  ├── .env
  ├── .gitignore
  ├── LICENSE
  ├── main.py
  ├── pyproject.toml
  ├── README.md
  ├── requirements.txt
  └── uv.lock
  ```




  - **.venv:** Entorno virtual, en este caso lo he creado con `uv sync`

  - **app:**  Archivos concretos propios de la instancia de la aplicación, en muchos casos son los relacionados con el tema, las traducciones, las rutas que pueden cambiar de una instalación a otra. En este caso además es la aplicación visual, el framework utilizado para crear la aplicación web.

  - **assets:** Archivos fuente originales que normalmente necesitan procesamiento de alguna forma y que suelen acabar
     en la carpeta static, en este caso metí lo scss

  - **scss:** Aquí se guardan los archivos scss o sass, que mejoran la forma de crear las hojas de estilo en cascada, en este proyecto yo he creado más del 90% de los estilos. Algo que no me gusta ni se me da bien y que es mejor dejárselo a la IA, recomiendo usar la herramienta sass para automatizar el proceso de compilado

  - **static:** Se guardan los ficheros que el servidor suele enviar al cliente la primera vez que los solicita y luego los suele guardar en el cliente o los cachea y no los vuelve a pedir. CSS, JS, imágnees

  - **css:** Aquí van las hojas de estilo en cascada. He utilizado una especie de herencia y composición, por eso he creado dentro de esta carpeta otra llamada componentes, para diferenciar las vistas de la página de los componentes reutilizables

  - **js** Aquí van los archivos de javascript. Aplico la misma lógica que en css. En este caso destacar que se creo un *task_list.js* para animar básicamente las tarjetas de tarea, tanto al redimensionar la ventana como a la hora de la edicción y cierre de la tarjeta

  - **templates**: Aquí van las plantillas Jinja2 creadas en flask, las cuales permiten recibir parámetros, utilizar condicionales (if), bucles (for), macros, declaración de variables globales (set) y locales (with), traducir textos con ayuda de babel, interpolación de variables({{var}})

  - **components**: Aquí van los componentes reutilizables, mediante macros para su definición, permiten simular una función, recibir parámetros, establecer valores por defecto. Luego la puedes invocar mediante {{func()}}. Se llamará cuando se esté renderizando el sitio donde haya sido incrustada

  - **language_switch.html**: Componente que representa el selector de idiomas, una vez se pulsa se traduce automáticamente utilizando la extensión flask_babel

  - **switch.html**: Componente que representa un cambio de estado, sólo hay un estado seleccionado válido a la vez

  - **task_card.html**: Componente que reprsenta la tarea mediante el formato de tarjeta. Es uno de los más importantes pues gestionan las tareas individualmente

  - **task_list.html**: Componente que representa la lista de tareas. LLeva dentro un filtro de ordenación

  - **toogle.html**: Componente que representa dos estados y que alterna entre ellos en cada pulsación del elemento

  - **base.html**: Es la plantilla base de toda la página de la cuál extiende el resto de páginas

  - **index.html**: Es la página de entrada a la aplicación y que contiene el selector del idioma, el título, el crear la tarea, y la lista de tareas

   - **translations**: Se guardan las traducciones para los diferentes idiomas de la página. Actualmente se soportan español, gallego e inglés. Los archivos de extensión po, son los que hay que configurar manualmente con las traducciones deseadas.

   - **__init__.py**: punto de entrada a la aplicación, cuando alguien importa app, se inicializa el módulo creando el objeto app o application. Es donde se configura la aplicación, eso incluye el idioma, base de datos, variables de entorno, etc

   - **babel.cfg**: la configuración de flask_babel, que le dice donde mirar para extraer las traducciones y luego aplicarlas, por defecto bajo la carpeta templates y los archivos py del proyecto. Yo en este proyecto sólo las he usado en las plantillas. Con la función o alias _('clave o id de la traducción'). También se puede usar dentro de un bloque de jinja2 {% trans %}

   - **config.py**: Las clases de configuración. Por defecto, si creas una clase config con solo atributos en mayúsculas y valores simples. Podrías usar la función app.from_object para agregar esos valores al objeto app.config como si fuese un mapa. En mi caso he usado un decorador @dataclass para crear una clase propia de configuración. Luego instancie esa clase para obtener un objeto singleton para toda la aplicación

   - **extensions**: Aquí se crean los singletons de servicios y extensiones que luego serán accesibles desde cualquier punto de la aplicación. De hecho, en el init.py es donde luego se configuran esos objetos creados en extensions.

   - **messages.pot**: Se crea cuando se utiliza el subcomando `pybabel extract`, que contiene la plantilla base con las traducciones del programa y que se usará para crear las traducciones de los diferentes idiomas cuando se use `pybabel init` o `pybabel update`

   - **routes.py**: Empezar diciendo que normalmente se usan blueprints para agrupar rutas o features con diferentes funcionalidades. Al ser una aplicación tan básica, metí todo junto bajo el mismo espacio. Es uno de los ficheros más importantes pues representa lo que se va a mostrar o enviar al cliente despues de renderizarlo a html, css y javascript. Contiene cierta lógica de negocio, utiliza servicios, que en mi caso son los de conexión a la base de datos. Además, es el encargado de llamar a las plantillas concertas para decidir cual renderizar. Cada ruta en flask crea su propio contexto. Es importante abrir una conexión y cerrar la conexión a la base de datos.

   - **core**: representa en muchos frameworks el núcleo del proyecto, la lógica de negocio común entre diverentes features y rutas. Además no debe contener elementos visuales como componentes o vistas de página. Así puedes reutilizarlo para otro proyecto, siempre que la lógica de negocio sea la misma. Por eso no debe tener ninguna dependencia a la app de flask.

   - **bootstrap**: la inicialización de la lógica de negocio y backends, normalmente aquí irían la creación de las bases de datos, repositorios, datasources, servicios, configuraciones

   - **databases_bootstrap**: inicalización y conexiones a la base de datos

   - **repositories_bootstrap**: creación de los repositorios

   - **services_bootstrap**: creación de los servicios

   - **config**: configuraciones del backend y lógica de negocio ajenas a flask

   - **db_config**: configuración de utilidad para saber que bases datos, datasources y repositorios admite este backend

   - **datasources**: directorio con las interfaces de los orígenes de datos, es la API que va a usar el repositorio para conectarse y utilizar estas fuentes de datos.

   - **dtos**: son los objetos de definición de datos, es decir, los modelos que realmente se guardan en los datasources. Por ejemplo los registros o filas o documentos guardados en una base de datos

   - **task_dto**: es el modelo que representa una fila, registro o modelo en la tabla tareas del datasource tarea

   - **impl**: las implementaciones concretas de las interfaces que van en el directorio datasources

   - **sqlite**: aquí van las implementaciones concretas referentes al uso de este sistema gestor del base de datos, es decir, la api para trabajar con sus bases de datos, tablas, etc

   - **sqlite_task_datasource**: implementación concreta para trabajar con la tabla de tareas de sqlite, normalmente transforman las filas de las bases de datos en un dto concreto

   - **task_datasource**: representa la api de la tarea contra el orígen de datos

   - **entities**: los modelos que son usados en nuestra aplicación, normalmente se parecen pero no tienen que ser iguales a los datasources. En mi aplicación se repiten bastante, pero en un app más grande y real pueden varias bastante. Además suelen tener alguna función de utilidad que los dtos igual no tienen.

   - **task**: la entidad tarea con la que trabaja nuestra aplicación y sirve para que los servicios la utilicen y les proporcione las tareas a flask, que luego son utilizadas en las rutas, blueprints y templates

   - **repositories**: contiene las interfaces de los repositorios (API) que luego son utilizados por los servicios

   - **repositories_impl**: implementaciones concretas de los repositorios

   - **local**: son los repositorios locales de nuestra aplicación

   - **local_task_repository**: es la implementación concreta del respositorio tarea

   - **task_repository**: es la interfaz que representa la API de la tarea, es la que usarán los servicios o usecases

   - **services**: contiene los servicios utilizados por la aplicación, proveen de funcionalidades, datos y estados a la aplicación, normalmente de manera centralizada y como instancias singleton

   - **task_service**: es el servicio que representa la tarea, se utiliza para todo lo relacionado con la administración de la tarea por parte de nuestra aplicación. La pueden utilizar diferentes rutas y plantillas.

   - **instance**: aquí van objetos de la instancia concreta de nuestro proyecto, el que se va a desplegar en un sitio web concreto y que no deben ser replicados en otras instalaciones. Algo parecido al archivo .env que contiene variables de entorno con valores concretos

   - **.env**: aquí se ponen las variables de entorno que luego se cargarán en la consola gracias al paquete *python_dotenv*. En mi aplicación es necesario crear una variable de entorno llamada SECRET_KEY para poder utilizar las sesiones en flask. Las sesiones en flask realmente se guardan en una cookie en el cliente, sin cifrar pero firmadas con esta clave secreta. No se guardan los datos en el servidor, cualquier programa que entienda base64, mismamente una IA, puede leer los datos y la firma. Pero si cambias los datos de sesión de la cookie como lo que sí que está guardado en el servidor es la clave secreta, el usuario no puede cambiarlos a su antojo porque entonces los datos quedarían inválidos. Creo que se usa hmac-sha1 para la firma.

   - **.gitignore**: Contiene los filtros, para decidir que archivos no van a ser controlados por el control de versiones, normalmente son ficheros y objetos propios de cada equipo de desarrollo, que se pueden obtener en el equpo de destino aplicando una serie de comandos y herramientas para generarlos de nuevo.

   - **LICENSE**: Contiene la licencia para usar estre proyecto. Uso una de las más permisivas que es la MIT. Es un proyecto escolar y para aprendizaje.

   - **main.py**: aquí se crea el objeto app o application y en desarrollo se corre un servidor flask, podemos ejecutar la aplicación flask desde aquí pero no es obligatorio, de hecho, en producción no hace falta usarlo

   - **README.md**: se refiere a este documento, donde se suele dar una descripción del mismo, como instalarlo, ejecutarlo y consideraciones para el que quiera utilizarlo. Esta vez va más extenso de lo normal. Habitualmente hay una carpeta docs, y ciertas partes que he expuesto aquí hubieran acabado distribuidos en varios archivos bajo esa carpeta docs.

   - **pytproject.toml**: declara las versiones de los requerimientos y dependencias del proyecto, es utilizada por la herramienta uv junto con uv.lock para instalarlas y sincronizar.

   - **requirements.txt**: declara las dependencias exactas del proyecto, las versiones actuales que están siendo usadas. Es utilizada por la herramienta pip para poder instalarlas.

   - **uv.lock**: son los requerimientos y dependencias del proyecto con las versiones actuales que están siendo usadas. Posee información como el orígen de datos, la distribución o el wheel de cada paquete o dependencia.



## Como desplegar la aplicación

### Pasos previos, escoger una de las dos opciones:

### Opcion 1: Instalación de `uv` (muy recomendable - opcional)

  - ***Opcion 1: Windows cmd/powershell***

    ```shell
      winget install --id=astral-sh.uv -e
    ```

  - ***Opcion 2: Windows powershell***

    ```Powershell
      powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

  - ***Opción 3: Linux/MacOS***

    ```shell
      curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

    ***Cerrar el terminal y abrir uno nuevo***

    ***Ejecuta este comando para saber que está bien instalado**

    ```shell
      uv --version
    ```

### Opcion 2: Instalación de pymanager

  - ***Opcion 1: Windows cmd/powershell***

    ```powershell
      winget install 9NQ7512CXL7T
    ```

    También se puede instalar desde:

    - [Microsoft Store](https://apps.microsoft.com/detail/9NQ7512CXL7T)
    - [Página oficial de Python](https://www.python.org/downloads/)

    Una vez instalado, puedes, aunque no es necesario, cerrar y volver a abrir la terminal.

    ```shell
      py --version
    ```

  - ***Opcion 2: Linux***

    Instalar pyenv

    Desde Bash, teniendo previamente instalados Git y curl:

    ```bash
      curl -fsSL https://pyenv.run | bash
    ```

    Añadir las siguientes líneas al archivo `~/.bashrc`:

    ```bash
      export PYENV_ROOT="$HOME/.pyenv"
      export PATH="$PYENV_ROOT/bin:$PATH"
      eval "$(pyenv init - bash)"
    ```

    Recargar la configuración:

    ```bash
      source ~/.bashrc
    ```

    Instalar las dependencias de compilación, en las distribuciones compatibles:

    ```bash
      pyenv install-prerequisites
    ```

### Instalación de la aplicación

1. Sitúate en el directorio dónde quieres descargar esta aplicación y la clonamos con el siguiente comando, podemos poner un nombre personalizado si no queremos que cree una carpeta de nombre poop_04_t01

   ***En algunas versiones de windows necesitas descargar git primero: [git windows](https://git-scm.com/install/windows)

    - ***Opcion 1***

      ```shell
      git clone https://github.com/tutorgaliza/poop_04_t01.git
      ```

    - ***Opcion 2***

      ```shell
      git clone https://github.com/tutorgaliza/poop_04_t01.git nombre_personalizado_carpeta
      ```

3. Entramos en la aplicación, si en git clone hemos personalizado el nombre de la carpeta, debemos poner ese nombre

    - ***Opcion 1***

      ```shell
      cd poop_04_t01
      ```

    - ***Opcion 2***

      ```shell
      cd nombre_personalizado_carpeta
      ```

4. Instalación python, creación del entorno virtual e instalación de dependencias

    1. ***Opción 1*** (*recomendada*): `UV`

        Como he desplegado la aplicación en [pythonanywhere](https://tutorgaliza.pythonanywhere.com/), he restringido la versión de python a la 3.13.X, que es la que tienen instalada en su sistema. Pero si tu quieres utilizar otra versión con este proyecto puedes cambiar esta línea del ***pyproject.toml***

        ```TOML
        requires-python = "==3.13.*"
        ```

        por ejemplo a ésta (se recomienda python 3.12 o superior):

        ```TOML
        requires-python = ">=3.12"
        ```

        A continuación debemos instalar una versión de python si no tenemos una ya instalada en el sistema o no la queremos usar y preferimos la administrada por `uv`

        ```shell
        uv python install 3.13
        ```

        Ver versiones instaladas de python, sólo administradas por uv. Si quieres ver todas las instaladas en el sistema elimina la opción `--managed-python`

        ```shell
        uv python list --only-installed --managed-python
        ```

        Para ver el directorio de instalación de python administrado por uv. En windows suele ser en la carpeta Roaming dentro de tu usuario

        ```shell
        uv python dir
        ```

        Para crear el entorno virtual e instalar las dependencias del proyecto utilizaremos la opción `sync` que crea el entorno virtual si hace falta, lee el *pyproject.toml* y *uv.lock*, y descarga las dependencias necesarias. Con la opción --lock (opcional) haremos que tenga que leer el fichero `uv.lock` y no cree uno nuevo ni lo modifique, útil para desarrollo o trabajo en equipo.

        ```shell
        uv sync --locked
        ```
        Activar el entorno virtual, ***debería cambiar el prompt del sistema a (todo-app)***

          | Terminal   | Comando                          |
          | ---------- | -------------------------------- |
          | Powershell | `.\.venv\Scripts\Activate.ps1` |
          | CMD        | `.venv\Scripts\activate.bat`   |
          | Bash / Zsh | `source .venv/bin/activate`    |

    2. ***Opción 2***: `py` | `pyenv` y `pip`

        + Instalar python. Si ya hemos instalado el `pymanager`, ahora instalamos python, recomendable la 3.12 o superior, aquí el archivo *.toml* de uv no cuenta

          1. ***Opción 1: Windows***

              Utilizando py (pymanager)

              ```powershell
              py install 3.13
              ```

              Comprobar la versión instalada:

              ```powershell
              py -3.13 --version
              ```

          2. ***Opción 2: Linux / MacOs***

              Utilizando pyenv

              ```bash
              pyenv install 3.13
              pyenv global 3.13
              ```

              Comprobar la versión instalada:

              ```bash
              python3 --version
              ```

        + Ahora creamos el entorno virtual

          ***Ejecutar el comando correspondiente desde la raíz del proyecto.***

          | Sistema operativo  | Comando                      |
          | ------------------ | ---------------------------- |
          | Windows            | `py -3.13 -m venv .venv`   |
          | Linux con pyenv    | `python3 -m venv .venv`     |
          | macOS con pyenv    | `python3 -m venv .venv`     |
          | macOS con Homebrew | `python3.13 -m venv .venv` |

        + Activar el entorno virtual, *debería cambiar el prompt del sistema*

          | Terminal   | Comando                          |
          | ---------- | -------------------------------- |
          | Powershell | `.\.venv\Scripts\Activate.ps1` |
          | CMD        | `.venv\Scripts\activate.bat`   |
          | Bash / Zsh | `source .venv/bin/activate`    |

        + Instalar dependencias del proyecto

          ***Con el entorno virtual activado***

          ```bash
          python -m pip install -r requirements.txt
          ```

          O

          ```bash
          pip install -r requirements.txt
          ```

4. Creamos el archivo de entorno **.env** en la raíz del proyecto, generamos un secreto y se lo asignamos a una variable de entorno de nombre **APP_SECRET_KEY**

    ***Con el entorno virtual activo***

    - ***Opcion 1*** - Crear de cero (sobreescribir) el archivo **.venv** con su clave

      ```shell
      python -c "import secrets; from pathlib import Path; Path('.env').write_text ('APP_SECRET_KEY=' + secrets.token_hex(32) + '\n', encoding='utf-8')"
      ```

    - ***Opcion 2*** - Generar la clave y actualizar el fichero ya creado manualmente

      ```shell
      python -c "import secrets; print('APP_SECRET_KEY=' + secrets.token_hex(32))"
      ```

5. Actualizamos las traducciones
   
    Debido a que en git no se trackean los archivos ***.pot*** ni ***.mo***, los debemos crear nosotros en el servidor a través de las plantillas jinja, ficheros python de la aplicación y los ***.po***, que contienen las traducciones manuales de la aplicación

    Primero se extrae la plantilla principal sacada de los templates y ficheros python, que es la base para las traducciones, esto genera el ***messages.pot***

    Luego se actualizan las traducciones, sin sobreescribir, las ya existentes. En nuestro caso no haría ni falta si lo creamos habiendo clonado el proyecto de cero. Pero es necesario si el proyecto sigue modificándose.

    Y el último paso compilas las traducciones para generar los ficheros ***.mo*** binarios usados por el proyecto

    ```shell
    pybabel extract -F app/babel.cfg -o app/messages.pot app

    pybabel update -i app/messages.pot -d app/translations

    pybabel compile -d app/translations
    ```

5. Ejecución de la aplicación

    1. ***Opción 1*** (*recomendada*): `UV`

        *En producción se recomienda no depender del servidor web de flask*

        1. *Opcion1:* Sin depender del main.py de mi proyecto y así establecer el puerto que quieras fácilmente. Sustituye el puerto por uno que no esté siendo usado.

            ```shell
            uv run flask --app app:create_app run --port 8888
            ```

        2. *Opcion 2:* Utilizar el main.py, tendrías que editar el puerto que escucha en ese archivo.

            ```shell
            uv run ./main.py
            ```

    2. ***Opción 2***: `python`

        ```shell
        python ./main.py
        ```


6. Salir del entorno virtual (Opcional)

    ```bash
    deactivate
    ```

7. Exportar requirements.txt (Opcional)

    Aunque al usar uv para gestionar el proyecto no haría falta, puede ser útil si otras personas necesitan usar pip para instalar las dependencias

    1. ***Opcion 1***: `uv extract`

        si quieres que se parezca el requirements generado por pip, se pueden quitar los hashes y no incluír las dependencias de desarrollo, usa el uv.lock para generarlo, así que sólo extrae lo necesario para que funcione el proyecto, no utiliza todo lo instalado en el entorno virtual

        ```shell
        uv export --no-dev --no-hashes -o requirements.txt
        ```

    2. ***Opcion 2***: `pip freeze`

        siempre ejecutarlo dentro del entorno virtual

        ```shell
        pip freeze > requirements.txt
        ```
        O
        ```shell
        python -m pip freeze > requirements.txt
        ```


## Tecnología y Herramientas utilizadas

### Resumen:

  * `uv` - Gestor de binarios, herramientas y dependencias de python
  * `sass` - Preprocesador de CSS
  * `pybabel` - Extension de flask para automatizar traducciones a diferentes idiomas en una app flask
  * **python-dotenv** - biblioteca de Python que permite cargar variables de entorno definidas en un archivo .env.
  * **Flask**- microframework web de código abierto para Python que permite desarrollar aplicaciones web, servicios web y API REST
  * **sqlite3** - es un módulo de la biblioteca estándar de Python que permite acceder a bases de datos SQLite.
  SQLite es un Sistema gestor de bases de datos relaciones, de código abierto y que usa el lenguaje SQL.

### **`UV`**

  * Herramienta creada por *Astral* (creadores de `ruff`), desarrollada en lenguaje `rust`
  * Reúne varias herramientas en una, intención de remplazar a: `pip`, `pip-tools`, `pipx`, `poetry`, `pyenv`, `twine`, `virtualenv` y más

  - **Características principales:**

    * [10-100x](https://github.com/astral-sh/uv/blob/main/BENCHMARKS.md) más rapido que `pip`.
    * Proporciona [gestión de paquetes comprensiva](https://docs.astral.sh/uv/#projects),con un [lockfile universal](https://docs.astral.sh/uv/concepts/projects/layout/#the-lockfile).
    * [Ejecuta scripts](https://docs.astral.sh/uv/#scripts), with support for [inline dependency metadata](https://docs.astral.sh/uv/guides/scripts/#declaring-script-dependencies).
    * [Instala y gestiona](https://docs.astral.sh/uv/#python-versions) diferentes versiones de python.
    * [Ejecuta e instala](https://docs.astral.sh/uv/#tools) herramientas publicadas como paquetes de python.
    * Incluye una [interfaz compatible con pip](https://docs.astral.sh/uv/#the-pip-interface) por si necesitas usar comandos pip pero con un incremento de rendimiento.
    * Soporta estilo Cargo (gestor de paquetes de rust) [workspaces](https://docs.astral.sh/uv/concepts/projects/workspaces/) para proyectos escalables.
    * Eficiente en cuanto a espacio en disco, con una [cache global](https://docs.astral.sh/uv/concepts/cache/) para dependencias duplicadas entre proyectos
    * Instalable con rust o python via curl o pip.
    * Soporta macOS, Linux, y Windows.


### **`SASS`**

  * (Syntactically Awesome Style Sheets)
  * Preprocsador CSS que permite escribir hojas de estilo usando el lenguaje sass y con la herramienta de comandos sass, compilar automáticamente a css
  * uso básico: `sass -watch rutaorigen:rutadestino`

  Sass admite dos sintaxis:

  | Sintaxis | Extensión | Características                           |
  | -------- | ---------- | ------------------------------------------ |
  | SCSS     | `.scss`  | Utiliza llaves y puntos y coma, como CSS   |
  | SASS     | `.sass`  | Utiliza la indentación en lugar de llaves |

  Actualmente, la implementación oficial es **Dart Sass**.

  - **Características principales:**

    - Variables.
    - Anidamiento de selectores.
    - Reutilización de código mediante mixins.
    - Funciones personalizadas.
    - Operadores aritméticos y lógicos.
    - Estructuras de control y bucles.
    - Modularización mediante `@use` y `@forward`.
    - Herencia de estilos mediante `@extend`.
    - Generación de archivos CSS comprimidos.
    - Compilación automática al detectar cambios.

  - **Instalación**

    1. Instalación mediante `npm` (Windows, Linux y macOS)

        Este método es común a los tres sistemas operativos.

        1. Instalar [Node.js](https://nodejs.org/), que incluye el gestor de paquetes npm.

        2. Instalar Sass globalmente:

            ```bash
            npm install -g sass
            ```

    2. Instalación mediante `chocolatey` [Chocolatey](https://chocolatey.org/):

        ```powershell
        choco install sass
        ```

    3. Instalación mediante `brew` [Homebrew](https://brew.sh/):

        ```bash
        brew install sass/sass/sass
        ```

    4. Instalación manual:

        No es necesario instalar Node.js ni ningún otro entorno de ejecución si se utiliza la distribución independiente de Dart Sass.

        1. Descargar la versión correspondiente al sistema operativo y arquitectura desde: https://github.com/sass/dart-sass/releases
        2. Descomprimir el archivo descargado.
        3. Añadir la carpeta `dart-sass` a la variable de entorno `PATH`.
        4. Abrir una nueva terminal.

  - **Comprobar instalación**

    ```bash
    sass --version
    ```

  - **Compilar un archivo**

    ```bash
    sass styles.scss styles.css
    ```

  - **Compilar un directorio completo**

    ```bash
    sass scss:css
    ```

  - **Compilar automáticamente cuando se produzcan cambios**

    ```bash
    sass --watch styles.scss:styles.css
    ```

  - **También se puede monitorizar un directorio completo:** es la opción que he usado yo

    ```bash
    sass --watch scss:css
    ```

  - **Generar CSS comprimido**

    ```bash
    sass --style=compressed styles.scss styles.css
    ```

### **`PYBABEL`**

  Flask-Babel es una extensión de Flask que permite internacionalizar una aplicación (i18n) y adaptar su contenido a diferentes idiomas y regiones (l10n).

  - **Características**

    - Traducir textos de Python y de plantillas Jinja2.
    - Formatear fechas y horas según la región.
    - Formatear números, porcentajes y monedas.
    - Gestionar zonas horarias.
    - Gestionar traducciones en singular y plural.
    - Detectar el idioma preferido del navegador.

  - **Instalación**

    Usando `uv`:

    ```shell
    uv add flask-babel
    ```
    Usando `pip`:

    ```shell
    pip install flask-babel
    ```

  - **Crear babel.cfg dentro de la carpeta donde esta la app flask**

    ```cfg
    [python: **.py]

    [jinja2: **/templates/**.html]

    encoding = utf-8
    ```

    *si usas pybabel dentro del entorno virtual no hace falta poner `uv run pybabel`*

  - **Extraer los textos de las plantillas**

    ```shell
    pybabel extract -F app/babel.cfg -o app/messages.pot app
    ```

  - **Crear archivos de traducción** ***(solo 1 vez)***

    ```shell
    pybabel init -i app/messages.pot -d app/translations -l en
    ```

  - **Editar los archivos messages.po, con las traducciones deseadas**

    ```po
    msgid "Lista de tareas"
    msgstr "Task list"
    ```

  - **Compilar-Actualizar las traducciones (cuando cambias el valor de los textos en el .po)**

    ```shell
    pybabel compile -d app/translations
    ```

    | Extensión | Finalidad                         |
    | --------- | --------------------------------- |
    | `.pot`    | Plantilla de textos extraídos     |
    | `.po`     | Catálogo de traducciones editable |
    | `.mo`     | Catálogo de traducciones compilado |


  - **Actualizar traducciones (cuando agregas nuevos textos en tus plantillas)**

    ```shell
    pybabel extract -F app/babel.cfg -o app/messages.pot app

    pybabel update -i app/messages.pot -d app/translations

    pybabel compile -d app/translations
    ```

  - **Si quieres otro directorio diferente a translations**

    Además de cambiarlo arriba en los comandos anteriores, debes cambiarlo en la configuración de la app de flask

    ```python
    app = Flask(__name__)
    ...
    app.config['BABEL_TRANSLATION_DIRECTORIES'] = 'translations'
    ...
    Babel(app, locale_selector=get_locale)
    ```

### **PYTHON_DOTENV**

  - **Instalación**

    Usando `uv`:

    ```shell
    uv add python-dotenv
    ```
    Usando `pip`:

    ```shell
    pip install python-dotenv
    ```

  - **Editar archivos .env**

    ```.env
    APP_SECRET_KEY=mi_clave_secreta
    DATABASE_HOST=localhost
    DATABASE_PORT=3306
    DEBUG=True
    ```

  - **Utilización en python**

    ```python
    import os
    from dotenv import load_dotenv

    load_dotenv()

    secret_key = os.getenv('APP_SECRET_KEY')
    ```

  - **Sobreescribir valores**

    ```python
    load_dotenv(override=True)
    ```

  - **Especificar la ubicación del archivo**

    He tenido que usar esta opción en el servidor *pythonanywhere* para que funcionase, por como actúa la función de busqueda *find_dotenv*, que en el equipo local suele funcionar pero en el servidor igual no

    ```python
    from pathlib import Path
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).parent.parent / '.env')
    ```

  - **Integración con flask**

    Así se usa en este proyecto

    ```python
    load_dotenv()
    app.config.from_prefixed_env(prefix='APP')
    ```

  - **Importante: quitarlo del control de versiones `git`**

    Agregarlo al .gitignore

    ```.gitignore
    .env
    ```

### **FLASK**

  Flask es un framework web de código abierto para Python que permite desarrollar aplicaciones web, servicios web y API REST.

  - **Características**

    - Enrutamiento de peticiones HTTP.
    - Gestión de peticiones (`request`) y respuestas (`response`).
    - Motor de plantillas Jinja2.
    - Gestión de sesiones y cookies.
    - Gestión de archivos estáticos.
    - Gestión de errores HTTP.
    - Modularización mediante *blueprints*.
    - Servidor web de desarrollo integrado.
    - Depurador y recarga automática durante el desarrollo.
    - Herramientas para realizar pruebas automatizadas.
    - Ampliación de funcionalidades mediante extensiones.
    - Compatibilidad con el estándar WSGI.

  - **Principales dependencias**

    | Biblioteca | Finalidad |
    | --- | --- |
    | Werkzeug | Gestión de HTTP, enrutamiento y servidor de desarrollo. |
    | Jinja2 | Motor de plantillas. |
    | MarkupSafe | Escapado seguro de contenido HTML. |
    | ItsDangerous | Firma de datos, como las cookies de sesión. |
    | Click | Interfaz de línea de comandos. |
    | Blinker | Sistema de señales y eventos. |

  - **Extensiones**

    Flask permite incorporar funcionalidades adicionales según las
    necesidades del proyecto.

    | Extensión | Finalidad |
    | --- | --- |
    | Flask-Babel | Internacionalización y localización. |
    | Flask-SQLAlchemy | Integración con SQLAlchemy. |
    | Flask-Login | Gestión de la autenticación de usuarios. |
    | Flask-WTF | Formularios y protección CSRF. |
    | Flask-Migrate | Migraciones de bases de datos. |
    | Flask-Session | Almacenamiento de sesiones en el servidor. |
    | Flask-CORS | Gestión de peticiones entre distintos orígenes. |


  - **Instalación**

    Usando `uv`:

    ```shell
    uv add flask
    ```
    Usando `pip`:

    ```shell
    pip install flask
    ```


### **SQLITE3**

  - **¿Qué es SQLite?**

    SQLite es un sistema gestor de bases de datos relacionales de código abierto que utiliza el lenguaje SQL.

    A diferencia de otros sistemas gestores de bases de datos, no necesita un servidor de bases de datos independiente.

    El motor de base de datos se ejecuta dentro del propio proceso de la aplicación y almacena los datos en un archivo local.

  - **Características**

    - No requiere un servidor independiente.
    - No requiere configuración inicial del servidor.
    - Es multiplataforma.
    - Almacena la base de datos en un archivo.
    - Permite crear bases de datos en memoria.
    - Soporta transacciones ACID.
    - Soporta claves primarias y foráneas, índices, vistas y triggers.
    - Utiliza pocos recursos.
    - Permite múltiples lectores concurrentes, aunque solamente
      un escritor simultáneo por base de datos.
    - Es adecuado para aplicaciones locales, prototipos y
      aplicaciones web con una carga de escritura moderada.

  - **SQLite3 en Python**

    `sqlite3` es un módulo de la biblioteca estándar de Python que permite acceder a bases de datos SQLite.

  - **Instalación**

    El módulo `sqlite3` viene incluido habitualmente en las distribuciones de Python para Windows, Linux y macOS.

    Por tanto, no es necesario instalarlo mediante `pip` ni `uv`, ni declararlo como dependencia en `pyproject.toml`
    o `requirements.txt`.

  - **Comprobar la instalación**

    Puedes usar `python` en windows, si estás dentro del entorno virtual es lo mismo que usar `uv run python`

    ```bash
    python -c "import sqlite3; print(sqlite3.sqlite_version)"
    ```

  - **Interfaz de línea de comandos**

    A partir de ***Python 3.12*** se puede utilizar el módulo `sqlite3` como una interfaz interactiva de línea de comandos:

    ```bash
    python -m sqlite3 database.db
    ```
    O
    ```bash
    sqlite3 database.db
    ```

    También se puede instalar la herramienta de línea de comandos independiente de SQLite desde su página oficial:

    https://www.sqlite.org/download.html

    Esta herramienta es opcional y no es necesaria para utilizar SQLite desde Python.
