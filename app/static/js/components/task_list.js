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

  const id = suffix && !suffix.includes("/") ? suffix : null;
  return id;
}

async function beginTransition(actualizar) {
  const transition = document.startViewTransition(actualizar);

  try {
    await transition.ready;
    console.log("Transición iniciada correctamente");
  } catch (error) {
    console.error("Error en la transición:", error);
  }

  await transition.finished;
}

async function open(id, animate = true) {
  if (inTransition || activeId !== null) return;
  // if (enTransicion || idActivo !== null || !rellenar(id)) return;
  const origen = getTaskCardElement(id);
  if (!origen) return;
  const copia = origen.cloneNode(true);
  // dialogo.showModal();
  inTransition = true;
  origen.style.viewTransitionName = "current-task";
  const update = () => {
    origen.style.viewTransitionName = "";
    origen.classList.add("Hide-Source");
    copia.style.viewTransitionName = "current-task";
    dialog.replaceChildren(copia);
    dialog.showModal();
    activeId = id;
    dialog.querySelector(".Task-Card-Content").focus({ preventScroll: true });
    // botonCerrar.focus({ preventScroll: true });
  };
  if (animate) await beginTransition(update);
  else update();
  // El nombre se retira al terminar para no crear duplicados.
  dialog.style.viewTransitionName = "";
  inTransition = false;
}
async function close(animate = true) {
  if (inTransition || activeId === null) return;
  inTransition = true;
  // simulamos el click en el icono save, así no tenemos
  // que crear un fetch para simular el post al sevidor, que ya está hecho en el html
  const dialogTaskCard = dialog.querySelector(".Task-Card");
  const sourceTaskCard = getTaskCardElement(activeId);
  dialogTaskCard.style.viewTransitionName = "current-task";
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
  updateTask.click();
}
async function syncUrl(animar = true) {
  const id = getIdFromUrl();
  if (id === activeId) return;
  if (activeId !== null) await close(animar);
  if (id !== null) await open(id, animar);
}
function browse(id) {
  if (inTransition || activeId === id) return;
  history.pushState({ nota: id }, "", id === null ? "/" : `${base}/${id}`);
  void syncUrl();
}

document.querySelectorAll(".Task-Card").forEach((nota) => {
  nota.addEventListener("click", () => browse(nota.dataset.taskId));
});

// Detecta un clic realmente fuera del rectángulo del diálogo.
dialog.addEventListener("click", (event) => {
  if (event.target !== dialog) return;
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
// Evita que Escape cierre el diálogo antes de la animación inversa.
dialog.addEventListener("cancel", (event) => {
  event.preventDefault();
  browse(null);
});
window.addEventListener("popstate", () => {
  void syncUrl();
});

// document.addEventListener("DOMContentLoaded", () => {
//     syncUrl();
// });
window.addEventListener("load", () => {
  syncUrl();
});

const taskList = document.querySelector(".Task-List");
const taskCards = taskList.querySelectorAll(":scope > .Task-Card");

const positions = new WeakMap();
const animations = new WeakMap();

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

const observer = new ResizeObserver(animatePositions);

animatePositions();

observer.observe(taskList);

taskCards.forEach((task) => observer.observe(task));
