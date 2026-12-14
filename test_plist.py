import plistlib
import tempfile
from pathlib import Path
from unittest.mock import patch
from comparar import comparar, normalizar

with tempfile.TemporaryDirectory() as carpeta:
    base = Path(carpeta)
    a, b = base / "antes.plist", base / "después.plist"
    contenido = {"ñ": [1, 2], "datos": b"abc", "activo": True}
    a.write_bytes(plistlib.dumps(contenido, sort_keys=False))
    b.write_bytes(plistlib.dumps(contenido, fmt=plistlib.FMT_BINARY))
    assert normalizar(a) == normalizar(b)
    contenido["ñ"].reverse()
    b.write_bytes(plistlib.dumps(contenido, fmt=plistlib.FMT_BINARY))
    assert normalizar(a) != normalizar(b)
    originales = a.read_bytes(), b.read_bytes()
    binario = base / "Contents/MacOS/DiffMerge"
    binario.parent.mkdir(parents=True)
    binario.touch()
    def probar(args):
        assert "--ro2" in args
        for ruta, origen in zip(args[-2:], (a, b)):
            assert Path(ruta).read_bytes() == normalizar(origen)
            assert Path(ruta).stat().st_mode & 0o777 == 0o400
    with patch("comparar.subprocess.run", side_effect=lambda args: (probar(args),type("R",(),{"returncode":0}))[1]) as proceso:
        assert comparar(a,b,base) == 0
        assert not Path(proceso.call_args[0][0][-1]).exists()
    assert originales == (a.read_bytes(), b.read_bytes())
    print("XML, binario, orden de listas, permisos y limpieza correctos")
