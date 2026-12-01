"""SQLexer — transpilador de SQL a Python.

Uso:
    python src/main.py archivo.sql [--tokens] [--arbol] [--ast] [--tercetos] [--breve] [--no-ejecutar] [-o CARPETA]

Genera <nombre>_intermedio.txt, <nombre>_generado.py y <nombre>_salida.txt en la carpeta
de salida (por omisión salida/). Código de salida: 0 correcto, 1 léxico/sintáctico,
2 semántico, 3 ejecución.
"""

import io
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "generated"))      # lexer y parser generados por ANTLR

from antlr4.tree.Trees import Trees

from ast_builder import ConstructorAST
from codegen import GeneradorIntermedio, listado_tercetos, tabla_cuadruplos
from codegen_python import GeneradorPython
from errors import ErrorReporter
from lexer import analizar_lexico, imprimir_tokens
from parser import analizar_sintactico
from semantic_analyzer import AnalizadorSemantico
from utils import arbol_ast, tabla_texto, titulo


class Duplicador(io.TextIOBase):
    """Escribe en la consola y además guarda todo para <nombre>_salida.txt."""
    def __init__(self, original):
        self.original = original
        self.buffer_texto = io.StringIO()

    def write(self, s):
        self.original.write(s)
        self.buffer_texto.write(s)
        return len(s)

    def flush(self):
        self.original.flush()


def compilar(fuente, nombre, opciones, carpeta_salida):
    """Corre todas las fases. Regresa (codigo_de_salida, ruta_python_o_None)."""
    reporter = ErrorReporter()

    titulo("FASE 1: ANÁLISIS LÉXICO")
    tokens, flujo = analizar_lexico(fuente, reporter)
    print(f"Tokens reconocidos: {len(tokens)}")
    if opciones["tokens"]:
        imprimir_tokens(tokens)
    if reporter.hay_errores("LEXICO"):
        print(f"Errores léxicos: {len(reporter.de_fase('LEXICO'))}")
    else:
        print("Tokens generados correctamente.")

    titulo("FASE 2: ANÁLISIS SINTÁCTICO")
    arbol = analizar_sintactico(flujo, reporter)
    if opciones["arbol"]:
        print(Trees.toStringTree(arbol, None, arbol.parser))
    if reporter.hay_errores():
        print("\nSe encontraron errores. El parser se recuperó después de cada uno y siguió")
        print("analizando, así que se muestran todos los errores del archivo:\n")
        reporter.imprimir()
        print(f"\nCompilación fallida: {len(reporter)} error(es) léxicos/sintácticos.")
        return 1, None
    programa = ConstructorAST().construir(arbol)
    print("Sin errores sintácticos.")
    print(f"AST construido: Programa con {len(programa.sentencias)} sentencia(s).")

    titulo("FASE 3: ANÁLISIS SEMÁNTICO")
    semantico = AnalizadorSemantico(reporter)
    semantico.analizar(programa)
    print("Tabla de símbolos:")
    print(tabla_texto(("Nombre", "Categoría", "Tipo", "Alcance", "Línea", "Detalle"),
                      semantico.tabla.filas(), (24, 13, 14, 22, 5, 60)))
    if opciones["ast"]:
        print("\nAST anotado con tipos:")
        print("\n".join(arbol_ast(programa, con_tipos=True)))
    if reporter.hay_errores():
        print("\nErrores semánticos:\n")
        reporter.imprimir()
        print(f"\nCompilación fallida: {len(reporter)} error(es) semánticos.")
        return 2, None
    print("Verificación de tipos: CORRECTA")
    print("Verificación de alcance y declaraciones: CORRECTA")

    titulo("FASE 4: GENERACIÓN DE CÓDIGO INTERMEDIO (cuartetos)")
    generador = GeneradorIntermedio()
    codigo = generador.generar(programa)
    c = generador.cont
    print(f"Cuartetos generados: {len(codigo)}  (temporales T: {c['T']}, etiquetas L: {c['L']}, "
          f"relaciones R: {c['R']}, bloques E: {c['E']})\n")
    cuartetos = tabla_cuadruplos(codigo)
    tercetos = listado_tercetos(codigo)
    if not opciones["breve"]:
        print(cuartetos)
    if opciones["tercetos"]:
        print("\nTercetos:\n" + tercetos)

    titulo("TRADUCCIÓN DEL CÓDIGO INTERMEDIO A PYTHON")
    os.makedirs(carpeta_salida, exist_ok=True)
    ruta_src = os.path.relpath(AQUI, os.path.abspath(carpeta_salida))
    python = GeneradorPython(nombre + ".sql", ruta_src).generar(codigo)
    compile(python, "<generado>", "exec")       # el código generado debe ser Python válido
    ruta_ci = os.path.join(carpeta_salida, nombre + "_intermedio.txt")
    ruta_py = os.path.join(carpeta_salida, nombre + "_generado.py")
    with open(ruta_ci, "w", encoding="utf-8") as f:
        f.write(f"Archivo fuente: {nombre}.sql\n\nCódigo intermedio (cuartetos): {len(codigo)} instrucciones\n\n"
                f"{cuartetos}\n\nTercetos de los bloques de expresión\n\n{tercetos}\n")
    with open(ruta_py, "w", encoding="utf-8") as f:
        f.write(python)
    print(f"Código Python generado: {python.count(chr(10))} líneas (sintaxis verificada).")
    print(f"  {ruta_ci}\n  {ruta_py}")
    return 0, ruta_py


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    # En Windows, al redirigir la salida a un archivo la consola usa cp1252;
    # se fuerza UTF-8 para que los acentos y los caracteres del árbol no fallen.
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    archivos = []
    opciones = {k: False for k in ("tokens", "arbol", "ast", "tercetos", "breve", "no-ejecutar")}
    carpeta_salida = os.path.join(os.path.dirname(AQUI), "salida")
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "-o":
            carpeta_salida = argv[i + 1]
            i += 1
        elif a.startswith("--") and a[2:] in opciones:
            opciones[a[2:]] = True
        else:
            archivos.append(a)
        i += 1
    if len(archivos) != 1:
        print(__doc__)
        return 64
    ruta = archivos[0]
    if not os.path.exists(ruta):
        print(f"Error: no se encontró el archivo '{ruta}'")
        return 66
    with open(ruta, encoding="utf-8") as f:
        fuente = f.read()
    nombre = os.path.splitext(os.path.basename(ruta))[0]

    salida_original = sys.stdout
    sys.stdout = Duplicador(salida_original)
    try:
        print("=" * 70)
        print("  SQLexer — TRANSPILADOR SQL -> PYTHON")
        print(f"  Archivo: {ruta}")
        print("=" * 70)
        codigo, ruta_py = compilar(fuente, nombre, opciones, carpeta_salida)

        if codigo == 0 and not opciones["no-ejecutar"]:
            titulo("EJECUCIÓN DEL PROGRAMA GENERADO")
            entorno = dict(os.environ, PYTHONIOENCODING="utf-8")
            resultado = subprocess.run([sys.executable, ruta_py], capture_output=True, text=True,
                                       encoding="utf-8", env=entorno)
            print(resultado.stdout, end="")
            if resultado.stderr:
                print(resultado.stderr, end="")
            if "0 con error." not in resultado.stdout:
                codigo = 3
        print(f"\nCódigo de salida: {codigo}")
    finally:
        texto = sys.stdout.buffer_texto.getvalue()
        sys.stdout = salida_original
    os.makedirs(carpeta_salida, exist_ok=True)
    with open(os.path.join(carpeta_salida, nombre + "_salida.txt"), "w", encoding="utf-8") as f:
        f.write(texto)
    return codigo


if __name__ == "__main__":
    sys.exit(main())
