"use strict";

// javascript creado para crear la animación de las tarjetas de las tareas
// así como para la animación cuando se edita una tarea

// el diálogo se abre ocupando el centro de la pantalla y oscureciendo el backdrop
// que es la zona alrededor del diálogo y puede ser que no se permite cerrar el diálogo
// incluso pulsando fuera del mismo, yo lo he hecho para que se cierre
// además de, por defecto, guardar la configuración aunque no se pulse el boton de guardar

const dialog = document.getElementById("dialog-task-card");
// esto es la ruta base, puede usarse desde una petición get normal o por formulario
const base = "/edit-task";
// el id de la tarjeta activa en ese momento
let activeId = null;
// para saber si está ocurriendo la animación
let inTransition = false;

// obtiene el elemento a través de su id, los atributos data se pueden generar dinámicamente
// con las plantillas jinja
function getTaskCardElement(id) {
  return document.querySelector(
    `.Task-Card[data-task-id="${CSS.escape(String(id))}"]`,
  );
}

// obtiene el id dado la url
function getIdFromUrl() {
  const baseUrl = base.replace(/\/$/, "");
  const path = location.pathname.replace(/\/$/, "");

  const suffix = path.startsWith(`${baseUrl}/`)
    ? path.slice(baseUrl.length + 1)
    : null;
  // esto no permite que haya más subrutas despues de /baseurl
  const id = suffix && !suffix.includes("/") ? suffix : null;
  return id;
}

// empieza la animación, es asíncrona
async function beginTransition(actualizar) {
  const transition = document.startViewTransition(actualizar);

  try {
    await transition.ready;
    // console.log("Transición iniciada correctamente");
  } catch (error) {
    console.error("Error en la transición:", error);
  }

  await transition.finished;
}

// abre el diálogo modal
async function open(id, animate = true) {
  if (inTransition || activeId !== null) return;
  // if (enTransicion || idActivo !== null || !rellenar(id)) return;
  const origen = getTaskCardElement(id);
  if (!origen) return;
  // se crea un clon profundo del origen
  const copia = origen.cloneNode(true);
  // esto evita que vuelva a hacer la animación si no ha terminado
  inTransition = true;
  // importante, el nombre de la transición debe ser igual en el origen y destino
  // este nombre también se utiliza en css
  origen.style.viewTransitionName = "current-task";
  // se llama al empezar la transición
  const update = () => {
    // ahora el origen se le quita el nombre porque se le va a dar al destino
    origen.style.viewTransitionName = "";
    // ocultamos la tarjeta en la pagina pero sigue ocupando el sitio físico, no esté visible
    origen.classList.add("Hide-Source");
    // este será el destino
    copia.style.viewTransitionName = "current-task";
    // el dialogo que se va a abrir, previamente remplazamos el contenido (su nodo hijo)
    // se remplaza con la copia de la tarjeta
    dialog.replaceChildren(copia);
    // aquí mostramos el dialogo modal
    dialog.showModal();
    // ya podemos decir que hay una tarjeta activa siendo editada
    activeId = id;
    // hace que el textarea se muestre sin haber hecho el scroll, desde el principio
    dialog.querySelector(".Task-Card-Content").focus({ preventScroll: true });
    // botonCerrar.focus({ preventScroll: true });
  };
  // si habilitamos la animación la ejecutamos
  if (animate) await beginTransition(update);
  else update();
  // El nombre se retira al terminar para no crear duplicados.
  dialog.style.viewTransitionName = "";
  // como la animación ya terminó, se puede iniciar otra
  // siempre y cuando no esté activa ninguna tarjeta
  inTransition = false;
}

// cierra el diálogo modal
async function close(animate = true) {
  // aqui la diferencia es que solo lo permite cerrar si existe una tarjeta activa
  if (inTransition || activeId === null) return;
  inTransition = true;

  // esta es la tarjeta editable actualmente
  const dialogTaskCard = dialog.querySelector(".Task-Card");
  // está es la tarjeta inicial, la de origen que ahora estaría oculta
  const sourceTaskCard = getTaskCardElement(activeId);
  // hacemos el inverso, del dialogo vamos a la pagina
  dialogTaskCard.style.viewTransitionName = "current-task";
  // recuperamos el elemento, botón, que representa el guardar la tarea
  const updateTask = dialog.querySelector(".Task-Card-Actions-Save");
  const update = () => {
    dialog.close();
    dialogTaskCard.style.viewTransitionName = "";
    sourceTaskCard.classList.remove("Hide-Source");

    sourceTaskCard.style.viewTransitionName = "current-task";
    activeId = null;
    sourceTaskCard.focus({ preventScroll: true });
  };
  if (animate) await beginTransition(update);
  else update();
  sourceTaskCard.style.viewTransitionName = "";
  inTransition = false;
  // simulamos el click en el icono save, así no tenemos
  // que crear un fetch para simular el post al sevidor, que ya está hecho en el html
  updateTask.click();
}

// decide basado en la url y en si hay una tarjeta activa si abrir, cerrar o no hacer nada
async function syncUrl(animar = true) {
  const id = getIdFromUrl();
  // la id de la url es igual a la que ya está activa, no se hace nada y se sale
  if (id === activeId) return;
  // primero miramos si hay otra tarjeta, abierta, si la hay cerramos ésta primero
  // luego abrimos la otra si había un id en la url
  if (activeId !== null) await close(animar);
  if (id !== null) await open(id, animar);
}

// actualiza el historial del navegador
function browse(id) {
  // si hay una animación en curso o la tarjeta ya está abierta, no salimos
  if (inTransition || activeId === id) return;
  // agregamos la nueva id de la tarea siempre que haya un id, no sabemos si es válido todavia
  // si no hay id volvemos al raíz
  history.pushState({ task: id }, "", id === null ? "/" : `${base}/${id}`);
  // aquí comprobamos el formato del id indirectamente, OJO: puede no existir en la base de datos
  void syncUrl();
}

//agregamos un evento click a todas las tarjetas de tarea,
// cuando se haga click ejecutamos la navegación y animación de la misma
document.querySelectorAll(".Task-Card").forEach((task) => {
  task.addEventListener("click", () => browse(task.dataset.taskId));
});

// Detecta un clic realmente fuera del rectángulo visible del diálogo.
dialog.addEventListener("click", (event) => {
  if (event.target !== dialog) return;
  // esto devuelve las dimensiones visibles del diálogo, en forma de rectángulo
  const r = dialog.getBoundingClientRect();
  // aquí vas a cerrar el diálogo pues haces click fuera de diálogo
  if (
    event.clientX < r.left ||
    event.clientX > r.right ||
    event.clientY < r.top ||
    event.clientY > r.bottom
  ) {
    browse(null);
  }
});

// si pulsamos ESC se cierra el diálogo y también se guarda la configuración
dialog.addEventListener("cancel", (event) => {
  event.preventDefault();
  browse(null);
});

// Evita que Escape cierre el diálogo antes de la animación inversa.
window.addEventListener("popstate", () => {
  void syncUrl();
});

// esto sucede si alguien mete una dirección directamente en el navegador,
// al cargar la pagina debemos comprobar y sincronizar la urls
window.addEventListener("load", () => {
  syncUrl();
});

// esta parte anima la fluidez y colocación de las tarjetas en el grid o columnas
// para eso debemos llevar las posiciones y las animaciones de cada tarjeta individualmente
const taskList = document.querySelector(".Task-List");
const taskCards = taskList.querySelectorAll(":scope > .Task-Card");

const positions = new WeakMap();
const animations = new WeakMap();

// diseñada con la IA
function animatePositions() {
  taskCards.forEach((taskCard) => {
    const newTask = {
      x: taskCard.offsetLeft,
      y: taskCard.offsetTop,
    };

    const olderTask = positions.get(taskCard);

    positions.set(taskCard, newTask);

    if (!olderTask) return;

    let dx = olderTask.x - newTask.x;
    let dy = olderTask.y - newTask.y;

    if (dx === 0 && dy === 0) return;

    const anim = animations.get(taskCard);

    // Recuperar el desplazamiento de la animación anterior
    if (anim?.playState === "running") {
      const transform = getComputedStyle(taskCard).transform;

      if (transform !== "none") {
        const matriz = new DOMMatrixReadOnly(transform);

        dx += matriz.m41;
        dy += matriz.m42;
      }
    }

    anim?.cancel();

    animations.set(
      taskCard,
      taskCard.animate(
        [
          { transform: `translate(${dx}px, ${dy}px)` },
          { transform: "translate(0, 0)" },
        ],
        {
          duration: 250,
          easing: "ease-out",
        },
      ),
    );
  });
}

// este observa el redimensionado de la página, y ejecuta la función de animación
const observer = new ResizeObserver(animatePositions);
// para la primera vez que carga la página también lo anime
animatePositions();

// debemos pasarles los elementos a observar
observer.observe(taskList);

taskCards.forEach((task) => observer.observe(task));
