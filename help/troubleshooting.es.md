# Solución de problemas

AutoLayoutTool muestra sus mensajes en la barra de mensajes, encima del mapa. Los detalles se escriben
en el registro de QGIS: **Ver → Paneles → Mensajes de registro**, pestaña *AutoLayoutTool*. Adjunte
este registro a cualquier informe de error.

| Mensaje | Causa y solución |
|---|---|
| *No hay datos cargados - abortando* | La zona del mapa está vacía (ninguna capa, o un mapa sin extensión). Cargue una capa o haga zoom sobre sus datos. |
| *Haga clic y arrastre en el mapa para dibujar un rectángulo* | La herramienta rectángulo recibió un simple clic. Pulse el botón del ratón, arrastre y suelte. |
| *El margen (… mm) es demasiado grande para el tamaño de página - abortando* | Los márgenes no dejan espacio para el mapa. Reduzca el margen o elija una página más grande en la [configuración](usage/settings.md). |
| *Tamaño de página '…' desconocido - se usa el tamaño de página predeterminado de QGIS* | El tamaño guardado no existe en este QGIS. Vuelva a elegir un tamaño de página en la configuración. |
| *No hay ninguna capa en el proyecto* / *No hay ninguna capa con extensión espacial en el proyecto* | El modo extensión de capas necesita al menos una capa con geometrías. |
| *La capa '…' no se pudo reproyectar - ignorada* | La capa no se puede convertir a la proyección del proyecto; compruebe su proyección. |
| *No se pudo calcular una extensión para las capas seleccionadas* | Ninguna de las capas marcadas tiene una extensión utilizable. |
| *Error al crear la composición: …* | Error inesperado. Infórmelo con el contenido del registro. |

## El mapa base da un mapa del mundo

En el modo extensión de capas, desmarque los servicios en línea y las teselas (OpenStreetMap, WMS…): su
extensión suele ser el mundo entero. Están desmarcados por defecto.

## La leyenda muestra demasiadas capas

La leyenda muestra las capas visibles en QGIS. Oculte las capas que no desee antes de crear la
composición, o edite la leyenda en el diseñador de composiciones.

## Informar de un error

Informe de los errores en el [gestor de incidencias](https://github.com/sylsta/AutoLayoutTool/issues),
con su versión de QGIS, los pasos para reproducir el problema y el contenido de la pestaña
*AutoLayoutTool* del registro.
