import random
from html import escape
from pathlib import Path
from uuid import uuid4

import streamlit as st
import streamlit.components.v1 as components

from juego import PALABRAS, TAMANO, casillas_entre, crear_tablero


st.set_page_config(page_title="Sopa de letras", page_icon="🔎", layout="centered")

COLORES = (
    "#ff9aa2", "#ffc078", "#ffe66d", "#b8e986",
    "#73d9a8", "#75dce2", "#91baff", "#d0a6ff",
)
tablero_interactivo = components.declare_component(
    "tablero_interactivo", path=str(Path(__file__).parent / "tablero")
)


def nueva_partida():
    categoria = random.choice(tuple(PALABRAS))
    st.session_state.partida = {
        "categoria": categoria,
        "tablero": crear_tablero(PALABRAS[categoria]),
        "encontradas": {},
        "id": uuid4().hex,
        "aviso": "",
        "celebrar": False,
    }


def seleccionar(inicio, fin):
    partida = st.session_state.partida
    casillas = casillas_entre(inicio, fin)
    texto = "".join(partida["tablero"][f][c] for f, c in casillas)
    palabras = PALABRAS[partida["categoria"]]
    palabra = next((p for p in palabras if p == texto or p == texto[::-1]), None)
    if palabra is None:
        partida["aviso"] = "No es una palabra de la lista. ¡Inténtalo de nuevo!"
    elif palabra in partida["encontradas"]:
        partida["aviso"] = f"Ya encontraste {palabra}."
    else:
        partida["encontradas"][palabra] = casillas
        partida["aviso"] = ""
        if len(partida["encontradas"]) == len(palabras):
            partida["celebrar"] = True


def seleccion_valida(seleccion):
    if not isinstance(seleccion, dict):
        return False
    if not isinstance(seleccion.get("id"), str) or not seleccion["id"]:
        return False
    if not isinstance(seleccion.get("partida"), str):
        return False
    for extremo in ("inicio", "fin"):
        posicion = seleccion.get(extremo)
        if not isinstance(posicion, list) or len(posicion) != 2:
            return False
        if any(type(coordenada) is not int or not 0 <= coordenada < TAMANO for coordenada in posicion):
            return False
    return True


st.markdown(
    """
    <style>
    .stApp {
        background-color: #dff4ff;
        background-image:
            radial-gradient(ellipse 220px 80px at 15% 20%, white 45%, transparent 75%),
            radial-gradient(ellipse 280px 95px at 85% 30%, white 45%, transparent 75%),
            radial-gradient(ellipse 200px 75px at 25% 75%, white 45%, transparent 75%),
            radial-gradient(ellipse 250px 90px at 80% 85%, white 45%, transparent 75%);
        background-attachment: fixed;
        color: #242038;
    }

    .stApp h1, .stApp h2, .stApp h3,
    .stApp p, .stApp label {
        color: #242038;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🔎 Sopa de letras")
#st.write("Encuentra todas las palabras escondidas. ¡Pueden estar en cualquier dirección!")

if "partida" not in st.session_state:
    nueva_partida()

partida = st.session_state.partida
if "id" not in partida:
    partida["id"] = uuid4().hex
palabras = PALABRAS[partida["categoria"]]
encontradas = partida["encontradas"]
#st.subheader(f"Categoría: {partida['categoria']}")
#st.progress(len(encontradas) / len(palabras), text=f"{len(encontradas)} de {len(palabras)} palabras")
#st.caption("Arrastra el dedo o el ratón sobre una palabra. También puedes pulsar su primera y última letra.")
if partida.get("aviso"):
    st.info(partida["aviso"])
if len(encontradas) == len(palabras):
    st.success("🎉 ¡Bravo, lo conseguiste!")
    if partida.get("celebrar"):
        st.balloons()
        partida["celebrar"] = False

colores_palabras = {
    palabra: COLORES[indice] for indice, palabra in enumerate(encontradas)
}
colores_casillas = [[[] for _ in range(TAMANO)] for _ in range(TAMANO)]
for palabra, casillas in encontradas.items():
    for fila, columna in casillas:
        colores_casillas[fila][columna].append(colores_palabras[palabra])


#st.subheader("Palabras por encontrar")
st.markdown(
    " · ".join(
        f'<span style="background-color: {colores_palabras[p]}; color: #242038; '
        f'padding: 2px 5px; border-radius: 4px;"><s>{escape(p)}</s></span>'
        if p in encontradas else f"<strong>{escape(p)}</strong>"
        for p in palabras
    ),
    unsafe_allow_html=True,
)


seleccion = tablero_interactivo(
    letras=partida["tablero"],
    colores=colores_casillas,
    partida=partida["id"],
    default=None,
    key="tablero_interactivo",
)
if seleccion is not None:
    if not seleccion_valida(seleccion):
        st.error("No se pudo procesar la selección del tablero.")
    elif seleccion["id"] != st.session_state.get("ultima_seleccion"):
        st.session_state.ultima_seleccion = seleccion["id"]
        if seleccion["partida"] == partida["id"]:
            seleccionar(seleccion["inicio"], seleccion["fin"])
            st.rerun()


st.button("🔄 Nueva partida", on_click=nueva_partida)
