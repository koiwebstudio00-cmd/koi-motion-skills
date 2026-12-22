# Restauración y producción

## Reproducir el ejemplo

Desde la carpeta de la skill, elegí una ruta nueva. El script recompone y verifica el paquete dividido. Incluye código, modelos, mapas, datos horneados, escena Luz.blend, capturas y seis PNG editoriales. Descarga hero, jazz, fuentes y película de la web de la propiedad. El plano privado queda fuera. Para restaurar sin red con el respaldo completo usá --medios /ruta/web/assets. El máster de redes se conserva en media/ del respaldo y se puede regenerar con walk.sh. Usá --offline para recuperar la parte local o --nogal para inspeccionar la versión previa sin descargar la película de roble.

```sh
python3 scripts/restaurar.py ./casa-prueba
cd casa-prueba
npm ci
npm run build
node prepare-web.mjs
node validate-path.mjs
npm test
node web-test.mjs
python3 -m http.server 8080 --directory web
```

Usá Node reciente compatible con sharp, Chrome con WebGL 2, Python 3 y FFmpeg. En modo offline omití las pruebas de medios hasta aportar los archivos en web/assets. La guía de recorrido continuo de este paquete prevalece sobre los comandos históricos de nueve tomas del README del ejemplo.

Para un plano nuevo ejecutá `node read.mjs "/ruta/plano.dwg"` y revisá unidades antes de reemplazar la geometría. Si cambian paredes o mobiliario estático, instalá Blender en PATH y ejecutá `npm run bake` antes del build. La cadena recalcula ao.bin, bounce.bin y sunset.bin, prepara el atlas, hornea con cycles/lightmap.py y empaqueta la luz. Para repetir únicamente la fase Cycles usá `npm run lightmap`. Conservá el orden de vértices entre horneado y visor. Los scripts históricos de exploración pueden requerir insumos externos.

## Imágenes y portada

Tomá capturas reales de la escena. Usá cada encuadre como referencia de ImageGen, una imagen por ambiente. Ejemplo de dirección para adaptar a la toma:

> Fotografía editorial de arquitectura residencial. Respetá exactamente perspectiva, aberturas, proporciones y muebles de la captura. Hormigón con poros finos, veta natural, lino y mármol con reflejos suaves. Luz cálida lateral y sombras de contacto. Una persona en movimiento con desenfoque de larga exposición, arquitectura nítida y verticales rectas. Sin textos ni marcas.

Compará cada resultado con el modelo. Corregí ventanas inventadas, escala humana y cantidad de banquetas. Guardá Fachada, Living, Cocina, Suite, Galeria y Pileta en media/editorial como PNG. prepare-web.mjs genera WebP de 840 y 1536 px. Conservá la galería. Para la portada usá la animación de IA del cliente en bucle de 10 s, sin pista de audio. Mantené un póster estático con movimiento reducido.

## Caminata y sonido

Trazá una curva a altura humana con mirada anticipada y pausas suaves. En cine.mjs verificá exterior, acceso, escalera, distribuidor, baño, dormitorios, terraza, regreso, suite, vestidor, baños, living, cocina, lavadero, galería y pileta. Ajustá la anticipación de puertas y la altura en escalones. Revisá validate-path.mjs y muestras de giros. Evitá deformar fotografías mediante profundidad aproximada, que estira muebles y bordes. Usá la geometría real para cada fotograma. Cycles aporta luz horneada y Three.js dibuja la película.

Para repetir la edición con material autorizado, desde el proyecto:

```sh
ffmpeg -i animacion.mp4 -an -vf scale=1280:720 -c:v libx264 -pix_fmt yuv420p -movflags +faststart web/assets/hero.mp4
ffmpeg -ss 14 -i Reservations_for_Two.mp3 -t 137 -vn -c:a aac -b:a 192k web/assets/jazz.m4a
python3 -m venv .venv
.venv/bin/python -m pip install numpy opencv-python
PYTHON=.venv/bin/python sh walk.sh
```

El audio descargado ya tiene el recorte desde 00:14. Activá jazz por gesto y pausalo durante la película para evitar duplicación. walk.sh produce 3288 fotogramas a 24 fps, rótulos informativos breves por ambiente, máster media/Casa-Rojas-Caminata.mp4 de 1080 × 1920 y film.mp4 de 810 × 1440. En equipos sin VideoToolbox sustituí h264_videotoolbox por libx264 en walk-encode.py y web-film.sh. Para otra duración ajustá trayectoria, música y número de cuadros de forma coordinada.

## Entrega

Verificá inicio, cuadro intermedio, final y audio con FFprobe y reproducción. Probá escritorio y móvil, carga del hero, jazz, galería, película, transición al visor, teclado, táctil y regreso. Usá Instrument Serif y Manrope, controles discretos y medios locales. Serví web/ desde la raíz. Tras publicar comprobá el alias, respuestas de archivos y reproducción remota. Archivá un respaldo local con máster y recursos porque el sitio activo puede cambiar.
