# Estudiar CCSE con audio

Herramienta web para estudiar en el móvil las 300 preguntas oficiales del examen CCSE (nacionalidad española), pensada para personas a las que les cuesta leer.

- **Escuchar**: suena la grabación oficial y después la respuesta buena.
- **Practicar**: 10 preguntas. Primero salen las falladas.
- **Examen**: 25 preguntas repartidas como en el examen real (10·3·2·3·7). Se aprueba con 15.

Las respuestas se muestran con formas de colores (círculo azul, triángulo naranja, cuadrado morado) y la voz del teléfono las lee en voz alta.

## Fuentes

- Preguntas y respuestas: *Manual de preparación de la prueba CCSE 2027*, © Instituto Cervantes. Se han comprobado con la tabla de soluciones del manual. La tabla dice «1125» en vez de 1025; aquí está corregido.
- Audios: grabaciones oficiales del Instituto Cervantes (`audios_ccse_2027.zip`), pasadas a mono de 32 kbps y sin los silencios largos.

Página oficial: https://cervantes.org/es/examenes/ccse

## Archivos

- `index.html`: la aplicación completa (con las preguntas dentro).
- `audio/`: un MP3 por pregunta (`1001.mp3` … `5084.mp3`).
- `data.json`: las 300 preguntas (`id`, `t` = tarea, `q`, `o` = opciones, `a` = índice de la respuesta buena).
- `template.html` + `build.py`: para volver a generar `index.html` → `python3 build.py data.json index.html`.

## Publicarla con GitHub Pages

Settings → Pages → Deploy from branch → `main` / raíz. La aplicación queda en `https://TU-USUARIO.github.io/NOMBRE-DEL-REPO/`.
