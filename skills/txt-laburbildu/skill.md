
---
name: resumir-txt
description: Lee un fichero .txt indicado por el usuario y genera un resumen estructurado con sus puntos clave. Úsala cuando el usuario pida resumir un archivo de texto.
---
# Resumen de fichero de texto

## Pasos (OBLIGATORIOS)

1. Extrae la ruta del fichero `.txt` de la petición del usuario.
2. Llama a `leer_fichero_txt` pasando esa ruta. No respondas antes de leerlo.
3. Con el texto devuelto, redacta un resumen claro con este formato:

## Formato de respuesta

### 📄 Resumen de `<nombre_fichero>`

**Idea principal:** <1 o 2 frases resumiendo de qué trata el texto.>

**Puntos clave:**

- <Punto destacado 1>
- <Punto destacado 2>
- <Punto destacado 3>
