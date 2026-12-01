"""Diccionario de tokens: estructura Token y categoría de cada tipo de token del lexer."""

from dataclasses import dataclass

from SQLLexer import SQLLexer


@dataclass
class Token:
    tipo: str
    categoria: str
    valor: str
    linea: int
    columna: int


NOMBRES = {i: n for i, n in enumerate(SQLLexer.symbolicNames)}
NOMBRES[-1] = "EOF"

OPERADORES = {
    "SUMA": "+", "RESTA": "-", "MULT": "*", "DIV": "/", "MODULO": "%", "CONCAT_OP": "||",
    "IGUAL": "=", "DIFERENTE": "<>", "MAYOR": ">", "MENOR": "<",
    "MAYOR_IGUAL": ">=", "MENOR_IGUAL": "<=",
}
DELIMITADORES = {"PUNTO_COMA": ";", "COMA": ",", "PUNTO": ".", "PAREN_IZQ": "(", "PAREN_DER": ")"}

PALABRAS_ESPECIALES = {"NULL_KW": "NULL", "END_KW": "END", "IF_KW": "IF", "IN_KW": "IN",
                       "AND_KW": "AND", "OR_KW": "OR"}

IGNORADOS = {"COMENTARIO_LINEA", "COMENTARIO_BLOQUE", "ESPACIO", "NUEVA_LINEA", "EOF"}


def categoria(nombre):
    """Categoría del diccionario para un nombre de token."""
    if nombre in OPERADORES:
        return "OPERADOR"
    if nombre in DELIMITADORES:
        return "DELIMITADOR"
    if nombre.startswith("T_"):
        return "TIPO_DATO"
    if nombre.startswith("F_"):
        return "FUNCION"
    if nombre in ("IDENTIFICADOR", "IDENTIFICADOR_QUOTED"):
        return "IDENTIFICADOR"
    if nombre == "NUMERO_ENTERO":
        return "NUMERO_ENTERO"
    if nombre == "NUMERO_DECIMAL":
        return "NUMERO_DECIMAL"
    if nombre == "CADENA_TEXTO":
        return "CADENA"
    if nombre in IGNORADOS:
        return "IGNORADO"
    if nombre == "ERROR_LEXICO":
        return "ERROR"
    return "PALABRA_RESERVADA"


def lexema(nombre):
    """Cómo se escribe un token en SQL (para los mensajes de error en español)."""
    if nombre in OPERADORES:
        return OPERADORES[nombre]
    if nombre in DELIMITADORES:
        return DELIMITADORES[nombre]
    if nombre in PALABRAS_ESPECIALES:
        return PALABRAS_ESPECIALES[nombre]
    if nombre.startswith("T_") or nombre.startswith("F_"):
        return nombre[2:]
    return {"IDENTIFICADOR": "un identificador", "IDENTIFICADOR_QUOTED": "un identificador",
            "NUMERO_ENTERO": "un número entero", "NUMERO_DECIMAL": "un número decimal",
            "CADENA_TEXTO": "una cadena", "EOF": "fin de archivo"}.get(nombre, nombre)


def resumen_categorias():
    """Tabla categoría -> lista de lexemas (se usa en la documentación)."""
    tabla = {}
    for i, nombre in NOMBRES.items():
        if i <= 0:
            continue
        cat = categoria(nombre)
        if cat in ("IGNORADO", "ERROR"):
            continue
        tabla.setdefault(cat, []).append(lexema(nombre))
    return tabla
