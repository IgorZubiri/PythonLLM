from pathlib import Path


def leer_fichero_txt(ruta: str) -> str:
    """Lee el contenido de un fichero de texto (.txt) y lo devuelve."""
    fichero = Path(ruta)
    if not fichero.exists():
        return f"Error: no existe el fichero '{ruta}'."
    if fichero.suffix.lower() != ".txt":
        return "Error: solo se admiten ficheros .txt."
    return fichero.read_text(encoding="utf-8")

def guardar_fichero_txt(ruta: str, contenido: str) -> str:
    """Guarda un texto en un fichero .txt en la ruta indicada."""
    fichero = Path(ruta).expanduser()
    fichero.parent.mkdir(parents=True, exist_ok=True)
    fichero.write_text(contenido, encoding="utf-8")
    return f"Fichero guardado correctamente en '{fichero}'."