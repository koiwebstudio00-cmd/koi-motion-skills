# Casa Rojas · The Point

Estas decisiones documentan el ejemplo. En otra propiedad mandan sus cotas, su orientación y la dirección de arte del cliente.

## Arquitectura y circulación

- Inspeccioná el DWG con read.mjs y separá capas, bloques y cotas por planta. Contrastá el contorno con las fachadas. Construí el volumen en model.js y verificá planta baja, alta y exterior por separado.
- Completá la pared del dormitorio inferior y ambos laterales. Usá hormigón visto oscuro en los paños lisos del frente, conservá los listones verticales de madera hasta el techo y colocá paneles solares sobre cubierta. Revisá también dinteles, aleros, barandas, encuentros y zócalos con luz rasante.
- Comprobá la proporción de cochera y escalera, las huellas y la llegada al piso superior. Ubicá el sedán familiar junto a la derecha, sin colisión. Mantené libres la entrada, la puerta de galería y el paso al baño junto a la heladera.
- Usá WASD o flechas y captura del puntero al entrar con un gesto. Enter libera el cursor y muestra el menú. En móvil ofrecé movimiento y giro táctiles. La tecla E alterna la puerta cercana de acceso, dormitorios y baños. Reservá la apertura coreografiada para la película. Probá hoja, bisagra, manija y paso en ambos sentidos. Limitá colisiones a arquitectura y obstáculos relevantes.

## Superficies y muebles

- Mapas PBR con albedo sRGB, normales OpenGL y rugosidad lineal. Proyectá en metros por cara. El roble original usa wood0/1/2.webp, escala 1,38, fuerza 0,78, rugosidad 0,56 y tinte 0xe1c3ac en la familia 0xb69270. Mantené la veta sin el giro extra del nogal. Los listones tienen su propia escala. Revisá con sol y lámparas.
- Conservá revoque claro, piedra, mármol pulido con reflejo y veta legible, heladera metálica separada del mueble posterior. Evitá espejos planos en la mesada. Sumá dos banquetas tapizadas con respaldo curvo y detalles de latón a la isla.
- Priorizá GLB optimizados para sofá beige, camas tapizadas con colchas y almohadas, sillas, lámparas, sanitarios, televisor y auto. Verificá caja envolvente, pivote y escala. Separá superficies de cama superpuestas para evitar parpadeo. Incorporá trama textil en almohadones, tiradores y juntas en placares, imágenes en libros y cuadros. Revisá borde, material del agua y profundidad de pileta.
- Conservá créditos de README.md y assets/detail-credits.md dentro del proyecto. Incluyen el Model 3 de Ameer Studio, recursos de Poly Haven, ambientCG y modelos de mobiliario. Comprobá licencias antes de reutilizar o distribuir en otro encargo.

## Luz, jardín y fluidez

Usá el HDRI de atardecer Bambanani para el día, cielo azul profundo y luminarias cálidas localizadas para la noche. Mostrá un indicador al cambiar hasta que esté listo el primer cuadro. Probá blancos del interior y altas luces del frente. Horneá oclusión, rebote e iluminación indirecta sobre la geometría fija. Mantené puertas y agua dinámicas. Revisá pérdidas de luz y costuras del atlas UV secundario.

Combiná árboles de copa irregular, troncos escaneados, helechos, arbustos y gramíneas curvas. En la referencia, tree_small_02 aporta la estructura, unas 10 300 hojas dan volumen y dos vistas con transparencia resuelven la distancia. Variá tamaño, giro y densidad. Mirá a través de los ventanales y desde el jardín para detectar repeticiones y hojas que flotan.

Medí en el equipo objetivo. Reutilizá geometría, texturas y sondas de reflexión. Reducí resolución en movimiento y recuperá nitidez en reposo. Reservá sombras de contacto y detalle costoso para equipos capaces. Conservá modos Fluido y Detalle, limitá la carga simultánea de video y WebGL y evitá renderizar una vista oculta.
