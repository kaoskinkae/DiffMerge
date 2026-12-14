"""Compara dos plist sin modificar los originales. Python 3.8 o posterior."""
import argparse
from pathlib import Path
import plistlib
import subprocess
import tempfile


def normalizar(ruta):
    with ruta.open("rb") as archivo:
        contenido = plistlib.load(archivo)
    return plistlib.dumps(contenido, fmt=plistlib.FMT_XML, sort_keys=True)


def comparar(izquierda, derecha, app):
    binario = app.resolve() / "Contents/MacOS/DiffMerge"
    if not binario.is_file():
        raise ValueError("No se encuentra DiffMerge. Indica la aplicación con --app.")
    with tempfile.TemporaryDirectory(prefix="comparar-plist-") as carpeta:
        argumentos = [str(binario), "--ro2", "--title1=Original",
                      "--title2=Revisión"]
        for nombre, ruta in [("Original", izquierda), ("Revision", derecha)]:
            copia = Path(carpeta) / (nombre + ".xml")
            copia.write_bytes(normalizar(ruta))
            copia.chmod(0o400)
            argumentos.append(str(copia))
        return subprocess.run(argumentos).returncode


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revision", type=Path)
    parser.add_argument("--app", type=Path, default=Path("/Applications/DiffMerge.app"))
    args = parser.parse_args()
    try:
        raise SystemExit(comparar(args.original, args.revision, args.app))
    except (OSError, ValueError, TypeError, plistlib.InvalidFileException, OverflowError) as error:
        parser.error(f"No se pudo preparar la comparación. Revisa los archivos. {error}")
