"""Nodos del Árbol de Sintaxis Abstracta (AST). Cada nodo guarda su línea y columna."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass(kw_only=True)
class Nodo:
    linea: int = 0
    columna: int = 0


@dataclass(kw_only=True)
class Expresion(Nodo):
    # Anotación del análisis semántico: tipo SQL del resultado
    tipo: Optional[str] = field(default=None, compare=False, repr=False)


@dataclass
class Literal(Expresion):
    valor: object


@dataclass
class Columna(Expresion):
    tabla: Optional[str]
    nombre: str
    # Anotación semántica: 'columna', 'variable' o 'parametro'
    simbolo: Optional[str] = field(default=None, compare=False, repr=False)


@dataclass
class Binaria(Expresion):
    op: str
    izq: Expresion
    der: Expresion


@dataclass
class Unaria(Expresion):
    op: str
    expr: Expresion


@dataclass
class Between(Expresion):
    expr: Expresion
    bajo: Expresion
    alto: Expresion
    negado: bool = False


@dataclass
class InLista(Expresion):
    expr: Expresion
    valores: list
    negado: bool = False


@dataclass
class InSubconsulta(Expresion):
    expr: Expresion
    consulta: "Select"
    negado: bool = False


@dataclass
class Like(Expresion):
    expr: Expresion
    patron: Expresion
    negado: bool = False
    insensible: bool = False


@dataclass
class EsNulo(Expresion):
    expr: Expresion
    negado: bool = False


@dataclass
class Exists(Expresion):
    consulta: "Select"


@dataclass
class SubconsultaEscalar(Expresion):
    consulta: "Select"


@dataclass
class Case(Expresion):
    base: Optional[Expresion]
    casos: list
    otro: Optional[Expresion]


@dataclass
class Ventana(Nodo):
    particion: list
    orden: list


@dataclass
class LlamadaFuncion(Expresion):
    nombre: str
    args: list
    estrella: bool = False
    distinto: bool = False
    ventana: Optional[Ventana] = None


@dataclass
class ItemOrden(Nodo):
    expr: Expresion
    desc: bool = False
    nulos_primero: Optional[bool] = None


@dataclass
class ItemSelect(Nodo):
    expr: Optional[Expresion]
    alias: Optional[str] = None
    nombre_salida: str = "*"


@dataclass
class TablaRef(Nodo):
    nombre: str
    alias: Optional[str] = None


@dataclass
class TablaDerivada(Nodo):
    consulta: "Select"
    alias: Optional[str] = None


@dataclass
class Join(Nodo):
    tipo: str
    izq: Nodo
    der: Nodo
    condicion: Optional[Expresion] = None


@dataclass
class Consulta(Nodo):
    """Un bloque SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ..."""
    items: list
    desde: list = field(default_factory=list)
    where: Optional[Expresion] = None
    group_by: list = field(default_factory=list)
    having: Optional[Expresion] = None
    distinto: bool = False
    top: Optional[int] = None
    agrupada: bool = field(default=False, compare=False, repr=False)   # anotación semántica


@dataclass
class CTE(Nodo):
    nombre: str
    columnas: list
    consulta: "Select"


@dataclass
class Select(Nodo):
    """SELECT completo: WITH + consultas unidas con UNION/INTERSECT/EXCEPT + ORDER BY + LIMIT."""
    consultas: list
    operadores: list = field(default_factory=list)
    ctes: list = field(default_factory=list)
    orden: list = field(default_factory=list)
    limite: Optional[int] = None
    desplazamiento: int = 0
    # Anotación semántica: columnas del resultado [(nombre, tipo)]
    columnas: list = field(default_factory=list, compare=False, repr=False)


@dataclass(kw_only=True)
class Sentencia(Nodo):
    texto: str = field(default="", compare=False, repr=False)


@dataclass
class SentenciaSelect(Sentencia):
    consulta: Select


@dataclass
class Insert(Sentencia):
    tabla: str
    columnas: Optional[list]
    filas: list


@dataclass
class Asignacion(Nodo):
    destino: str
    expr: Expresion


@dataclass
class Update(Sentencia):
    tabla: str
    asignaciones: list
    where: Optional[Expresion] = None


@dataclass
class Delete(Sentencia):
    tabla: str
    where: Optional[Expresion] = None


@dataclass
class Declare(Sentencia):
    nombre: str
    tipo_dato: str
    valor: Optional[Expresion] = None


@dataclass
class DefColumna(Nodo):
    nombre: str
    tipo_dato: str
    no_nulo: bool = False
    pk: bool = False
    unico: bool = False
    auto: bool = False
    default: Optional[Expresion] = None
    check: Optional[Expresion] = None
    referencia: Optional[tuple] = None


@dataclass
class Restriccion(Nodo):
    tipo: str
    nombre: Optional[str] = None
    columnas: list = field(default_factory=list)
    tabla_ref: Optional[str] = None
    columnas_ref: list = field(default_factory=list)
    expresion: Optional[Expresion] = None


@dataclass
class CreateTable(Sentencia):
    nombre: str
    columnas: list
    restricciones: list = field(default_factory=list)


@dataclass
class CreateView(Sentencia):
    nombre: str
    consulta: Select


@dataclass
class CreateIndex(Sentencia):
    nombre: str
    tabla: str
    columnas: list
    unico: bool = False


@dataclass
class CreateObjeto(Sentencia):
    tipo_objeto: str
    nombre: str


@dataclass
class Parametro(Nodo):
    nombre: str
    tipo_dato: str


@dataclass
class CreateRutina(Sentencia):
    tipo_rutina: str
    nombre: str
    parametros: list
    tipo_retorno: Optional[str]
    tabla: Optional[str]
    cuerpo: list


@dataclass
class AccionAlter(Nodo):
    accion: str
    def_columna: Optional[DefColumna] = None
    restriccion: Optional[Restriccion] = None
    nombre: Optional[str] = None
    nuevo_nombre: Optional[str] = None
    tipo_dato: Optional[str] = None


@dataclass
class Alter(Sentencia):
    tabla: str
    acciones: list


@dataclass
class Drop(Sentencia):
    tipo_objeto: str
    nombre: str
    modo: Optional[str] = None


@dataclass
class Truncate(Sentencia):
    tabla: str


@dataclass
class RenameTable(Sentencia):
    viejo: str
    nuevo: str


@dataclass
class Dcl(Sentencia):
    op: str
    privilegios: list
    tabla: str
    usuarios: list


@dataclass
class Tcl(Sentencia):
    op: str
    nombre: Optional[str] = None


@dataclass
class Programa(Nodo):
    sentencias: list
