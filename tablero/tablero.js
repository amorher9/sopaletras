(function () {
  "use strict";

  const tablero = document.getElementById("tablero");
  let partidaId = null;
  let inicioToque = null;
  let arrastre = null;
  let contador = 0;
  const instancia = Math.random().toString(36).slice(2);

  function enviar(tipo, datos) {
    window.parent.postMessage(Object.assign({ isStreamlitMessage: true, type: tipo }, datos), "*");
  }

  function ajustarAltura() {
    enviar("streamlit:setFrameHeight", { height: Math.ceil(tablero.getBoundingClientRect().height) });
  }

  function celdaEnPunto(x, y) {
    const elemento = document.elementFromPoint(x, y);
    const celda = elemento && elemento.closest(".celda");
    if (!celda || !tablero.contains(celda)) return null;
    return [Number(celda.dataset.fila), Number(celda.dataset.columna)];
  }

  function iguales(a, b) {
    return a[0] === b[0] && a[1] === b[1];
  }

  function casillasEntre(inicio, fin) {
    const df = fin[0] - inicio[0];
    const dc = fin[1] - inicio[1];
    if (df !== 0 && dc !== 0 && Math.abs(df) !== Math.abs(dc)) return [];
    const distancia = Math.max(Math.abs(df), Math.abs(dc));
    const casillas = [];
    for (let i = 0; i <= distancia; i += 1) {
      casillas.push([inicio[0] + i * Math.sign(df), inicio[1] + i * Math.sign(dc)]);
    }
    return casillas;
  }

  function mostrarSeleccion(casillas) {
    tablero.querySelectorAll(".celda").forEach(function (celda) {
      celda.classList.remove("seleccionada");
      celda.setAttribute("aria-pressed", "false");
    });
    casillas.forEach(function (posicion) {
      const celda = tablero.querySelector(
        '[data-fila="' + posicion[0] + '"][data-columna="' + posicion[1] + '"]'
      );
      if (celda) {
        celda.classList.add("seleccionada");
        celda.setAttribute("aria-pressed", "true");
      }
    });
  }

  function completar(inicio, fin) {
    inicioToque = null;
    mostrarSeleccion([]);
    contador += 1;
    enviar("streamlit:setComponentValue", {
      value: { id: instancia + "-" + contador, partida: partidaId, inicio: inicio, fin: fin },
      dataType: "json"
    });
  }

  function tocar(celda) {
    if (inicioToque === null) {
      inicioToque = celda;
      mostrarSeleccion([celda]);
    } else if (iguales(inicioToque, celda)) {
      inicioToque = null;
      mostrarSeleccion([]);
    } else {
      completar(inicioToque, celda);
    }
  }

  tablero.addEventListener("pointerdown", function (evento) {
    if (!evento.isPrimary || (evento.pointerType === "mouse" && evento.button !== 0)) return;
    const inicio = celdaEnPunto(evento.clientX, evento.clientY);
    if (!inicio) return;
    evento.preventDefault();
    arrastre = { id: evento.pointerId, inicio: inicio };
    tablero.setPointerCapture(evento.pointerId);
    mostrarSeleccion([inicio]);
  });

  tablero.addEventListener("pointermove", function (evento) {
    if (!arrastre || evento.pointerId !== arrastre.id) return;
    const fin = celdaEnPunto(evento.clientX, evento.clientY);
    mostrarSeleccion(fin ? casillasEntre(arrastre.inicio, fin) : []);
  });

  tablero.addEventListener("pointerup", function (evento) {
    if (!arrastre || evento.pointerId !== arrastre.id) return;
    const inicio = arrastre.inicio;
    const fin = celdaEnPunto(evento.clientX, evento.clientY);
    arrastre = null;
    if (!fin) {
      inicioToque = null;
      mostrarSeleccion([]);
    } else if (iguales(inicio, fin)) {
      tocar(fin);
    } else {
      completar(inicio, fin);
    }
  });

  tablero.addEventListener("pointercancel", function (evento) {
    if (!arrastre || evento.pointerId !== arrastre.id) return;
    arrastre = null;
    inicioToque = null;
    mostrarSeleccion([]);
  });

  tablero.addEventListener("click", function (evento) {
    if (evento.detail !== 0) return;
    const celda = evento.target.closest(".celda");
    if (celda) tocar([Number(celda.dataset.fila), Number(celda.dataset.columna)]);
  });

  tablero.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape") {
      inicioToque = null;
      mostrarSeleccion([]);
    }
  });

  window.addEventListener("message", function (evento) {
    if (evento.source !== window.parent || !evento.data || evento.data.type !== "streamlit:render") return;
    const args = evento.data.args;
    if (partidaId !== args.partida) {
      inicioToque = null;
      arrastre = null;
      partidaId = args.partida;
    }
    const activa = document.activeElement;
    const foco = activa && activa.classList.contains("celda")
      ? [activa.dataset.fila, activa.dataset.columna] : null;
    tablero.replaceChildren();
    args.letras.forEach(function (fila, f) {
      fila.forEach(function (letra, c) {
        const celda = document.createElement("button");
        celda.type = "button";
        celda.className = "celda";
        celda.dataset.fila = f;
        celda.dataset.columna = c;
        celda.textContent = letra;
        celda.setAttribute("aria-label", "Fila " + (f + 1) + ", columna " + (c + 1) + ", letra " + letra);
        celda.setAttribute("aria-pressed", "false");
        const colores = args.colores[f][c];
        if (colores.length === 1) {
          celda.style.background = colores[0];
        } else if (colores.length > 1) {
          const franjas = colores.map(function (color, i) {
            return color + " " + (i * 100 / colores.length) + "%, " +
              color + " " + ((i + 1) * 100 / colores.length) + "%";
          });
          celda.style.background = "linear-gradient(135deg, " + franjas.join(", ") + ")";
        }
        tablero.appendChild(celda);
      });
    });
    if (inicioToque) mostrarSeleccion([inicioToque]);
    if (foco) {
      const celda = tablero.querySelector('[data-fila="' + foco[0] + '"][data-columna="' + foco[1] + '"]');
      if (celda) celda.focus();
    }
    ajustarAltura();
  });

  window.addEventListener("resize", ajustarAltura);
  enviar("streamlit:componentReady", { apiVersion: 1 });
})();
