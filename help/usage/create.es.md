# Crear una composición

AutoLayoutTool crea una composición a partir de una zona del mapa, elegida de tres formas. La
composición es la misma en todos los modos: solo cambia la zona del mapa.

| Botón | Modo | Entrada del menú (**Complementos → AutoLayoutTool**) | Atajo |
|---|---|---|---|
| ![Extensión actual](../assets/button_layout.png){ width=24 } | Extensión actual | Crear un nuevo composición de impresión basado en la extensión actual | ++ctrl+exclam++ |
| ![Rectángulo](../assets/button_rectangle.png){ width=24 } | Rectángulo | *(solo en la barra de herramientas)* | |
| ![Extensión de capas](../assets/button_layers_extent.png){ width=24 } | Extensión de capas | Crear una nueva composición basada en la extensión de las capas seleccionadas… | |

## Extensión actual

El mapa de la composición muestra lo que muestra el mapa de QGIS. Primero haga zoom y desplácese en el
mapa de QGIS, luego haga clic en el botón.

## Rectángulo

1. Haga clic en el botón rectángulo ![](../assets/button_rectangle.png){ width=20 } de la barra de
   herramientas: queda pulsado.
2. En el mapa de QGIS, pulse el botón del ratón, arrastre y suelte: la composición se crea a partir
   del rectángulo dibujado.

La herramienta sigue activa: puede dibujar varios rectángulos seguidos. Vuelva a hacer clic en el
botón para salir de ella. Un simple clic, sin arrastrar, no dibuja nada: AutoLayoutTool pide hacer clic
y arrastrar.

## Extensión de capas

Una ventana muestra las capas del proyecto: el mapa de la composición cubre la extensión de las capas
marcadas, con un espacio alrededor. Véase [Extensión de capas](layers.md).

## Contenido de la composición

- **Página**: el tamaño elegido en la [configuración](settings.md) (por defecto, el que QGIS da a las
  nuevas composiciones), en horizontal cuando la zona es más ancha que alta, en vertical en caso
  contrario.
- **Mapa**: lo más grande posible en la página, respetando el margen en cada lado, y centrado. El
  margen es exacto en un eje y mayor en el otro, ya que el mapa conserva las proporciones de la zona.
- **Leyenda**: las capas visibles del proyecto, en sus grupos. Los grupos sin capa visible se omiten.
  La leyenda se ancla por su esquina a la esquina del mapa: se queda dentro del mapa sea cual sea su
  tamaño.
- **Barra de escala**: QGIS elige su unidad según la proyección y la escala del mapa: metros o
  kilómetros para las proyecciones métricas y geográficas, pies o millas para las imperiales.
- **Flecha norte**.

Cada elemento puede colocarse en otra esquina del mapa, u omitirse: véase [Configuración](settings.md).

## Nombre de la composición

La composición recibe el nombre elegido en la configuración (*Composición automática* por defecto). Si ya
existe una composición o un informe con ese nombre, AutoLayoutTool pregunta qué hacer:

- **Eliminar existente**: la composición anterior se sustituye;
- **Crear '*nombre* (1)'**: la nueva composición recibe el primer número libre;
- **Cancelar**: no se crea nada.
