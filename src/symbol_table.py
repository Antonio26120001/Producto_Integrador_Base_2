"""Tabla de símbolos: catálogo de tablas y vistas, rutinas y variables con alcances
(global y uno local por cada FUNCTION, PROCEDURE o TRIGGER).
"""

import copy
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class InfoColumna:
    nombre: str
    tipo: str
    no_nulo: bool = False
    pk: bool = False
    unico: bool = False
    auto: bool = False
    tiene_default: bool = False


@dataclass
class Simbolo:
    nombre: str
    categoria: str
    tipo: Optional[str] = None
    alcance: str = "global"
    nivel: int = 0
    linea: int = 0
    columnas: dict = field(default_factory=dict)
    parametros: list = field(default_factory=list)
    tabla: Optional[str] = None
    referencias: list = field(default_factory=list)

    def detalle(self):
        if self.categoria in ("TABLA", "VISTA", "CTE"):
            return ", ".join(f"{c.nombre} {c.tipo}" for c in self.columnas.values())
        if self.categoria == "FUNCION":
            params = ", ".join(f"{n} {t}" for n, t in self.parametros)
            return f"({params}) -> {self.tipo}"
        if self.categoria == "PROCEDIMIENTO":
            return "(" + ", ".join(f"{n} {t}" for n, t in self.parametros) + ")"
        if self.categoria in ("INDICE", "TRIGGER"):
            return f"sobre {self.tabla}"
        return ""


class Alcance:
    def __init__(self, nombre, nivel):
        self.nombre = nombre
        self.nivel = nivel
        self.simbolos = {}


class TablaSimbolos:

    def __init__(self):
        self.relaciones = {}
        self.rutinas = {}
        self.objetos = {}
        self.alcances = [Alcance("global", 0)]
        self.historial = []


    @property
    def actual(self):
        return self.alcances[-1]

    def entrar(self, nombre):
        self.alcances.append(Alcance(nombre, len(self.alcances)))

    def salir(self):
        self.alcances.pop()

    def declarar_variable(self, nombre, tipo, categoria="VARIABLE", linea=0):
        """Regresa el símbolo previo si ya existía en el MISMO alcance (redeclaración)."""
        clave = nombre.lower()
        previo = self.actual.simbolos.get(clave)
        if previo is not None:
            return previo
        s = Simbolo(nombre, categoria, tipo, self.actual.nombre, self.actual.nivel, linea)
        self.actual.simbolos[clave] = s
        self.historial.append(s)
        return None

    def buscar_variable(self, nombre):
        clave = nombre.lower()
        for alcance in reversed(self.alcances):
            if clave in alcance.simbolos:
                return alcance.simbolos[clave]
        return None


    def declarar_relacion(self, simbolo):
        self.relaciones[simbolo.nombre.lower()] = simbolo
        self.historial.append(simbolo)

    def buscar_relacion(self, nombre):
        return self.relaciones.get(nombre.lower())

    def eliminar_relacion(self, nombre):
        return self.relaciones.pop(nombre.lower(), None)


    def declarar_rutina(self, simbolo):
        self.rutinas[simbolo.nombre.lower()] = simbolo
        self.historial.append(simbolo)

    def buscar_rutina(self, nombre):
        return self.rutinas.get(nombre.lower())

    def declarar_objeto(self, simbolo):
        self.objetos[(simbolo.categoria, simbolo.nombre.lower())] = simbolo
        self.historial.append(simbolo)

    def buscar_objeto(self, categoria, nombre):
        return self.objetos.get((categoria, nombre.lower()))

    # ROLLBACK deshace también los cambios de esquema (CREATE/DROP/ALTER), así
    # que el catálogo se respalda en BEGIN / SAVEPOINT y se restaura en ROLLBACK.

    def respaldo(self):
        return copy.deepcopy((self.relaciones, self.rutinas, self.objetos, self.alcances[0].simbolos))

    def restaurar(self, respaldo):
        self.relaciones, self.rutinas, self.objetos, globales = copy.deepcopy(respaldo)
        self.alcances[0].simbolos = globales


    def filas(self):
        """Filas para imprimir la tabla de símbolos: nombre, categoría, tipo, alcance, línea, detalle."""
        return [(s.nombre, s.categoria, s.tipo or "-", s.alcance, s.linea, s.detalle())
                for s in self.historial]
