import random
import string


TAMANO = 10
PALABRAS = {
    "Animales": ("GATO", "PERRO", "CONEJO", "CABALLO", "DELFIN", "TORTUGA", "JIRAFA"),
    "Naturaleza": ("BOSQUE", "MONTAÑA", "ARBOL", "FLORES", "LLUVIA", "VIENTO", "ESTRELLA"),
    "Comida": ("MANZANA", "PLATANO", "QUESO", "TOMATE", "ARROZ", "GALLETAS", "NARANJA"),
    "Cocina: utensilios": ("SARTEN", "CUCHARA", "TENEDOR", "CUCHILLO", "BATIDOR", "COLADOR", "ESPATULA"),
    "Electrodomésticos": ("NEVERA", "LAVADORA", "HORNO", "TOSTADORA", "LICUADORA", "BATIDORA", "CONGELADOR"),
    "Deportes": ("FUTBOL", "TENIS", "NATACION", "BOXEO", "CICLISMO", "RUGBY", "VOLEIBOL"),
    "Trabajos": ("MAESTRO", "MEDICO", "PANADERO", "ABOGADO", "PILOTO", "BOMBERO", "MECANICO"),
    "Días de la semana": ("LUNES", "MARTES", "MIERCOLES", "JUEVES", "VIERNES", "SABADO", "DOMINGO"),
    "Planetas": ("MERCURIO", "VENUS", "TIERRA", "MARTE", "JUPITER", "SATURNO", "URANO", "NEPTUNO"),
    "Muebles": ("MESA", "SILLA", "SOFA", "ARMARIO", "ESTANTE", "CAMA", "ESCRITORIO"),
    "Ropa": ("CAMISA", "PANTALON", "FALDA", "VESTIDO", "ABRIGO", "CHAQUETA", "CALCETIN"),
    "Árboles": ("ROBLE", "PINO", "CEDRO", "SAUCE", "OLIVO", "ABETO", "ABEDUL"),
    "Plantas": ("HELECHO", "CACTUS", "BAMBU", "ALOE", "MENTA", "HIEDRA", "ROMERO"),
    "Minerales": ("CUARZO", "YESO", "HALITA", "CALCITA", "MICA", "PIRITA", "FLUORITA"),
    "Átomos y elementos": ("HIDROGENO", "HELIO", "CARBONO", "OXIGENO", "NITROGENO", "HIERRO", "SODIO"),
    "Colores": ("ROJO", "AZUL", "VERDE", "AMARILLO", "MORADO", "NARANJA", "BLANCO"),
    "Frutas": ("MANZANA", "PERA", "PLATANO", "SANDIA", "MANGO", "CEREZA", "FRESA"),
    "Verduras": ("LECHUGA", "ZANAHORIA", "CEBOLLA", "PEPINO", "BROCOLI", "ESPINACA", "APIO"),
    "Bebidas": ("AGUA", "LECHE", "CAFE", "ZUMO", "HORCHATA", "LIMONADA", "BATIDO"),
    "Postres": ("HELADO", "FLAN", "PASTEL", "NATILLA", "BROWNIE", "BIZCOCHO", "SORBETE"),
    "Instrumentos musicales": ("GUITARRA", "PIANO", "VIOLIN", "FLAUTA", "TAMBOR", "TROMPETA", "ARPA"),
    "Géneros musicales": ("ROCK", "SALSA", "JAZZ", "TANGO", "CUMBIA", "BOLERO", "REGGAE"),
    "Medios de transporte": ("COCHE", "TREN", "AVION", "BARCO", "BICICLETA", "AUTOBUS", "METRO"),
    "Partes del cuerpo": ("CABEZA", "MANO", "BRAZO", "PIERNA", "ESPALDA", "RODILLA", "OREJA"),
    "Profesiones de salud": ("MEDICO", "ENFERMERO", "DENTISTA", "CIRUJANO", "PEDIATRA", "OPTICO", "PARTERA"),
    "Herramientas": ("MARTILLO", "ALICATES", "TALADRO", "SERRUCHO", "LLAVE", "LIMA", "SIERRA"),
    "Útiles escolares": ("LAPIZ", "GOMA", "REGLA", "CUADERNO", "MOCHILA", "TIJERAS", "LIBRO"),
    "Materias escolares": ("HISTORIA", "GEOGRAFIA", "BIOLOGIA", "QUIMICA", "FISICA", "LENGUA", "MUSICA"),
    "Números": ("CERO", "UNO", "DOS", "TRES", "CUATRO", "CINCO", "SIETE"),
    "Meses": ("ENERO", "FEBRERO", "MARZO", "ABRIL", "MAYO", "JUNIO", "JULIO", "AGOSTO"),
    "Estaciones del año": ("PRIMAVERA", "VERANO", "OTOÑO", "INVIERNO"),
    "Clima": ("SOLEADO", "NUBLADO", "LLUVIOSO", "NEVADO", "HUMEDO", "SECO", "VENTOSO"),
    "Fenómenos naturales": ("HURACAN", "TORNADO", "TERREMOTO", "ARCOIRIS", "GRANIZO", "TRUENO", "RELAMPAGO"),
    "Océanos": ("PACIFICO", "ATLANTICO", "INDICO", "ARTICO", "AUSTRAL"),
    "Ríos": ("AMAZONAS", "NILO", "DANUBIO", "SENA", "RIN", "ORINOCO", "EBRO"),
    "Países": ("ESPAÑA", "MEXICO", "ARGENTINA", "COLOMBIA", "CHILE", "PERU", "CANADA"),
    "Ciudades": ("MADRID", "LIMA", "BOGOTA", "QUITO", "PARIS", "ROMA", "LONDRES"),
    "Continentes": ("AMERICA", "EUROPA", "ASIA", "AFRICA", "OCEANIA", "ANTARTIDA"),
    "Idiomas": ("ESPAÑOL", "INGLES", "FRANCES", "ITALIANO", "ALEMAN", "PORTUGUES", "JAPONES"),
    "Flores": ("ROSA", "TULIPAN", "MARGARITA", "ORQUIDEA", "CLAVEL", "LIRIO", "AMAPOLA"),
    "Aves": ("AGUILA", "PALOMA", "LORO", "BUHO", "CISNE", "GORRION", "FLAMENCO"),
    "Insectos": ("ABEJA", "HORMIGA", "MOSCA", "MARIPOSA", "ESCARABAJO", "GRILLO", "LIBELULA"),
    "Peces": ("SALMON", "ATUN", "SARDINA", "TRUCHA", "BACALAO", "MERLUZA", "ANCHOA"),
    "Animales marinos": ("BALLENA", "DELFIN", "PULPO", "FOCA", "TIBURON", "MEDUSA", "CANGREJO"),
    "Mascotas": ("PERRO", "GATO", "CONEJO", "HAMSTER", "CANARIO", "TORTUGA", "COBAYA"),
    "Animales de granja": ("VACA", "CERDO", "OVEJA", "CABRA", "GALLINA", "PATO", "CABALLO"),
    "Reptiles": ("IGUANA", "COCODRILO", "LAGARTO", "CAMALEON", "SERPIENTE", "TORTUGA", "GECO"),
    "Dinosaurios": ("DIPLODOCUS", "IGUANODON", "ALOSAURIO", "CARNOTAURO", "OVIRAPTOR", "DEINONICO", "MAIASAURA"),
    "Astronomía": ("GALAXIA", "COMETA", "ESTRELLA", "ECLIPSE", "SATELITE", "METEORITO", "NEBULOSA"),
    "Formas geométricas": ("CIRCULO", "CUADRADO", "TRIANGULO", "ROMBO", "OVALO", "RECTANGULO", "PENTAGONO"),
    "Materiales": ("MADERA", "VIDRIO", "PAPEL", "PLASTICO", "ALGODON", "CUERO", "CERAMICA"),
    "Metales": ("ORO", "PLATA", "COBRE", "HIERRO", "ALUMINIO", "ESTAÑO", "NIQUEL"),
    "Piedras preciosas": ("DIAMANTE", "RUBI", "ZAFIRO", "ESMERALDA", "OPALO", "TOPACIO", "AMATISTA"),
    "Ciencias": ("FISICA", "QUIMICA", "BIOLOGIA", "GEOLOGIA", "ECOLOGIA", "BOTANICA", "ZOOLOGIA"),
    "Tecnología": ("ORDENADOR", "PANTALLA", "TECLADO", "RATON", "IMPRESORA", "TABLETA", "ALTAVOZ"),
    "Internet": ("CORREO", "PAGINA", "ENLACE", "BUSCADOR", "NAVEGADOR", "SERVIDOR", "DOMINIO"),
    "Fotografía": ("CAMARA", "OBJETIVO", "FLASH", "ENFOQUE", "TRIPODE", "RETRATO", "PAISAJE"),
    "Cine": ("ACTOR", "DIRECTOR", "GUION", "PANTALLA", "ESCENA", "CAMARA", "ESTRENO"),
    "Teatro": ("ACTOR", "ESCENARIO", "PUBLICO", "TELON", "ENSAYO", "VESTUARIO", "GUION"),
    "Juegos": ("AJEDREZ", "DOMINO", "DAMAS", "PARCHIS", "NAIPES", "BINGO", "TRESENRAYA"),
    "Juguetes": ("MUÑECA", "PELOTA", "COMETA", "TROMPO", "CANICAS", "PUZLE", "TREN"),
    "Hogar": ("VENTANA", "PUERTA", "TECHO", "PARED", "SUELO", "ESCALERA", "PASILLO"),
    "Baño": ("JABON", "TOALLA", "DUCHA", "ESPEJO", "PEINE", "CEPILLO", "BAÑERA"),
    "Jardinería": ("MACETA", "SEMILLA", "REGADERA", "TIERRA", "ABONO", "PALA", "RASTRILLO"),
    "Accesorios": ("SOMBRERO", "BUFANDA", "GUANTES", "CINTURON", "GAFAS", "COLLAR", "RELOJ"),
    "Emociones": ("ALEGRIA", "TRISTEZA", "MIEDO", "SORPRESA", "CALMA", "ENOJO", "CARIÑO"),
    "Ajedrez": ("REY", "REINA", "TORRE", "ALFIL", "CABALLO", "PEON", "JAQUE"),
    "Atletismo": ("CARRERA", "SALTO", "MARATON", "DISCO", "JABALINA", "VALLAS", "RELEVOS"),
    "Baloncesto": ("CANASTA", "BALON", "PASE", "BOTE", "REBOTE", "TABLERO", "ARBITRO"),
    "Béisbol": ("BATE", "PELOTA", "GUANTE", "DIAMANTE", "LANZADOR", "RECEPTOR", "ENTRADA"),
    "Fútbol": ("PORTERO", "DELANTERO", "BALON", "GOL", "ARBITRO", "PENALTI", "ESTADIO"),
    "Natación": ("PISCINA", "BRAZADA", "ESPALDA", "MARIPOSA", "CROL", "GAFAS", "FLOTADOR"),
    "Ciclismo": ("BICICLETA", "PEDAL", "RUEDA", "CASCO", "CADENA", "MANILLAR", "SILLIN"),
    "Juegos Olímpicos": ("MEDALLA", "ANTORCHA", "PODIO", "ATLETA", "EQUIPO", "RECORD", "ESTADIO"),
    "Deportes acuáticos": ("SURF", "VELA", "REMO", "BUCEO", "PIRAGUA", "WATERPOLO", "NATACION"),
    "Artes marciales": ("JUDO", "KARATE", "TAEKWONDO", "AIKIDO", "KUNGFU", "KENDO", "SUMO"),
    "Aves rapaces": ("AGUILA", "HALCON", "BUITRE", "BUHO", "LECHUZA", "MILANO", "CONDOR"),
    "Aves acuáticas": ("PATO", "CISNE", "GARZA", "GAVIOTA", "PELICANO", "FLAMENCO", "PINGUINO"),
    "Anfibios": ("RANA", "SAPO", "TRITON", "SALAMANDRA", "AJOLOTE", "CECILIA", "GALLIPATO"),
    "Mamíferos": ("ELEFANTE", "LEON", "TIGRE", "BALLENA", "JIRAFA", "CANGURO", "OSO"),
    "Felinos": ("LEON", "TIGRE", "JAGUAR", "PUMA", "LINCE", "GATO", "LEOPARDO"),
    "Caninos": ("PERRO", "LOBO", "ZORRO", "COYOTE", "CHACAL", "DINGO", "FENEC"),
    "Primates": ("GORILA", "CHIMPANCE", "ORANGUTAN", "LEMUR", "MANDRIL", "MACACO", "GIBON"),
    "Roedores": ("RATON", "RATA", "ARDILLA", "CASTOR", "COBAYA", "HAMSTER", "CAPIBARA"),
    "Animales del desierto": ("CAMELLO", "FENEC", "ESCORPION", "SURICATA", "COYOTE", "IGUANA", "DROMEDARIO"),
    "Animales de la selva": ("JAGUAR", "TUCAN", "GORILA", "TAPIR", "ANACONDA", "PEREZOSO", "ORANGUTAN"),
    "Animales polares": ("PINGUINO", "MORSA", "FOCA", "BELUGA", "NARVAL", "RENO", "CARIBU"),
    "Animales nocturnos": ("BUHO", "LECHUZA", "MURCIELAGO", "MAPACHE", "TEJON", "POLILLA", "ERIZO"),
    "Hongos": ("SETA", "CHAMPIÑON", "LEVADURA", "MOHO", "TRUFA", "BOLETO", "COLMENILLA"),
    "Hierbas aromáticas": ("ALBAHACA", "ROMERO", "TOMILLO", "OREGANO", "MENTA", "PEREJIL", "CILANTRO"),
    "Especias": ("CANELA", "PIMIENTA", "COMINO", "CLAVO", "CURCUMA", "AZAFRAN", "PIMENTON"),
    "Cereales": ("TRIGO", "ARROZ", "MAIZ", "AVENA", "CEBADA", "CENTENO", "MIJO"),
    "Legumbres": ("LENTEJA", "GARBANZO", "JUDIA", "GUISANTE", "HABA", "SOJA", "ALUBIA"),
    "Frutos secos": ("ALMENDRA", "NUEZ", "AVELLANA", "PISTACHO", "CACAHUETE", "ANACARDO", "PIÑON"),
    "Panadería": ("BARRA", "BOLLO", "HOGAZA", "BAGUETTE", "MOLLETE", "ROSCA", "FOCACCIA"),
    "Quesos": ("MANCHEGO", "CHEDDAR", "BRIE", "GOUDA", "PARMESANO", "ROQUEFORT", "MOZZARELLA"),
    "Sabores": ("DULCE", "SALADO", "AMARGO", "ACIDO", "UMAMI", "PICANTE", "AGRIO"),
    "Gastronomía mexicana": ("TACO", "TAMAL", "POZOLE", "MOLE", "TOTOPO", "ENCHILADA", "GUACAMOLE"),
    "Gastronomía italiana": ("PIZZA", "PASTA", "LASAÑA", "RISOTTO", "RAVIOLI", "ÑOQUI", "TIRAMISU"),
    "Gastronomía japonesa": ("SUSHI", "RAMEN", "TEMPURA", "MISO", "ONIGIRI", "UDON", "SASHIMI"),
    "Construcción": ("LADRILLO", "CEMENTO", "ARENA", "VIGA", "MURO", "PLANO", "ANDAMIO"),
    "Electricidad": ("CABLE", "ENCHUFE", "BOMBILLA", "CORRIENTE", "VOLTAJE", "PILA", "CIRCUITO"),
    "Fontanería": ("TUBERIA", "GRIFO", "VALVULA", "DESAGUE", "LLAVE", "SIFON", "FUGA"),
    "Mecánica": ("MOTOR", "TORNILLO", "TUERCA", "ENGRANAJE", "PISTON", "FRENO", "EMBRAGUE"),
    "Oficina": ("ARCHIVO", "CARPETA", "GRAPADORA", "AGENDA", "BOLIGRAFO", "PAPEL", "SOBRE"),
    "Correspondencia": ("CARTA", "SOBRE", "SELLO", "BUZON", "PAQUETE", "POSTAL", "DESTINO"),
    "Costura": ("AGUJA", "HILO", "TELA", "BOTON", "TIJERAS", "DEDAL", "COSTURA"),
    "Pintura": ("PINCEL", "LIENZO", "OLEO", "ACUARELA", "PALETA", "CABALLETE", "RETRATO"),
    "Escultura": ("ARCILLA", "MARMOL", "CINCEL", "BUSTO", "ESTATUA", "BARRO", "BRONCE"),
    "Literatura": ("NOVELA", "CUENTO", "POEMA", "AUTOR", "LECTOR", "LIBRO", "CAPITULO"),
    "Poesía": ("VERSO", "RIMA", "ESTROFA", "POEMA", "METRICA", "SONETO", "POETA"),
    "Bailes": ("SALSA", "TANGO", "VALS", "CUMBIA", "SAMBA", "FLAMENCO", "MERENGUE"),
    "Festividades": ("NAVIDAD", "CARNAVAL", "PASCUA", "HALLOWEEN", "RAMADAN", "HANUKA", "DIWALI"),
    "Astronáutica": ("COHETE", "ORBITA", "MODULO", "SONDA", "NAVE", "DESPEGUE", "ATERRIZAJE"),
    "Volcanes": ("ETNA", "VESUBIO", "TEIDE", "KILAUEA", "MAUNALOA", "FUJI", "KRAKATOA"),
    "Islas": ("CUBA", "MALLORCA", "TENERIFE", "MADAGASCAR", "ISLANDIA", "SICILIA", "JAMAICA"),
}
DIRECCIONES = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
)


def crear_tablero(palabras, rng=None):
    rng = rng or random.Random()
    for _ in range(100):
        tablero = [[""] * TAMANO for _ in range(TAMANO)]
        for palabra in sorted(palabras, key=len, reverse=True):
            opciones = []
            for fila in range(TAMANO):
                for columna in range(TAMANO):
                    for df, dc in DIRECCIONES:
                        fin_fila = fila + (len(palabra) - 1) * df
                        fin_columna = columna + (len(palabra) - 1) * dc
                        if not (0 <= fin_fila < TAMANO and 0 <= fin_columna < TAMANO):
                            continue
                        if all(
                            tablero[fila + i * df][columna + i * dc] in ("", letra)
                            for i, letra in enumerate(palabra)
                        ):
                            opciones.append((fila, columna, df, dc))
            if not opciones:
                break
            fila, columna, df, dc = rng.choice(opciones)
            for i, letra in enumerate(palabra):
                tablero[fila + i * df][columna + i * dc] = letra
        else:
            return [
                [letra or rng.choice(string.ascii_uppercase + "Ñ") for letra in fila]
                for fila in tablero
            ]
    raise RuntimeError("No se pudo generar el tablero. Inténtalo de nuevo.")


def casillas_entre(inicio, fin):
    df = fin[0] - inicio[0]
    dc = fin[1] - inicio[1]
    if not (df == 0 or dc == 0 or abs(df) == abs(dc)):
        return []
    distancia = max(abs(df), abs(dc))
    paso_fila = (df > 0) - (df < 0)
    paso_columna = (dc > 0) - (dc < 0)
    return [
        (inicio[0] + i * paso_fila, inicio[1] + i * paso_columna)
        for i in range(distancia + 1)
    ]
