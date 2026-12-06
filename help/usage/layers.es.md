# Extensión de capas

Este modo encuadra el mapa sobre algunas capas del proyecto, por ejemplo su zona de estudio, sea lo
que sea lo que muestre el mapa de QGIS.

Haga clic en el botón **extensión de capas** ![](../assets/button_layers_extent.png){ width=20 } de la
barra de herramientas, o en **Complementos → AutoLayoutTool → Crear una nueva composición basada en la
extensión de las capas seleccionadas…**. Una ventana muestra las capas del proyecto, en sus grupos.

## Elegir las capas

- Marque las capas cuya extensión debe cubrir el mapa. Marcar un grupo marca todas sus capas.
- **Marcar todas** y **Desmarcar todas** cambian todas las capas a la vez.
- Las capas visibles están marcadas al abrir la ventana, **excepto los servicios en línea y las
  teselas** (WMS, WMTS, teselas XYZ como OpenStreetMap, servicios ArcGIS, WCS, WFS, OGC API Features,
  teselas vectoriales): un mapa base suele cubrir el mundo entero y daría un mapa del mundo. Aun así,
  puede marcarlas.
- Las capas sin extensión (capa vacía o no válida) aparecen en gris. Las tablas sin geometría no se
  muestran.

El botón **Aceptar** está disponible en cuanto hay al menos una capa marcada.

!!! note "Las capas marcadas solo sirven para encuadrar"
    Las capas marcadas solo sirven para calcular la zona del mapa. Como en los demás modos, el mapa y
    la leyenda muestran las capas **visibles** en QGIS. Una capa oculta en QGIS puede marcarse:
    encuadra el mapa, pero no aparece en él.

## Espacio alrededor

**Espacio alrededor (% en cada lado)** añade espacio alrededor de las capas: 5 % (el valor por
defecto) añade el 5 % de la anchura a la izquierda y a la derecha, y el 5 % de la altura arriba y
abajo, para que los objetos no toquen el marco del mapa. El valor va de 0 a 50 %; se recuerda el
último valor usado.

## Detalles

- Las capas en otra proyección se reproyectan a la del proyecto antes de combinar sus extensiones. Una
  capa que no se puede reproyectar se ignora, con un mensaje.
- Un punto aislado da una zona de 1 km × 1 km a su alrededor; puntos alineados dan una zona cuadrada.
- Si el proyecto no tiene ninguna capa, o ninguna capa con extensión espacial, la ventana no se abre y
  un mensaje explica el motivo.
