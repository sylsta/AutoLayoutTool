# Primeros pasos

1. Abra un proyecto de QGIS y haga zoom sobre la zona que desea imprimir.
2. Haga clic en el botón **Crear un nuevo composición de impresión basado en la extensión actual** de la
   barra de herramientas AutoLayoutTool, o pulse ++ctrl+exclam++.
3. La composición se abre en el diseñador de composiciones, lista para imprimir o exportar.

La composición contiene:

- el mapa, lo más grande posible dentro de los márgenes (10 mm por defecto), centrado en la página;
- la leyenda, con las capas y grupos visibles (esquina inferior izquierda por defecto);
- la barra de escala, en metros, kilómetros, pies o millas según el mapa (esquina superior derecha por
  defecto);
- la flecha norte (esquina superior izquierda por defecto).

La página está en horizontal cuando la zona es más ancha que alta, y en vertical en caso contrario.

!!! tip "Ya existe una composición con el mismo nombre"
    La composición se llama *Composición automática* por defecto. Si ya existe una composición con ese
    nombre, AutoLayoutTool pregunta si debe eliminarla o crear *Composición automática (1)*.

Para encuadrar el mapa de otra forma, dibuje un rectángulo o use la extensión de capas: véase
[Crear una composición](usage/create.md). Para mover los elementos o cambiar el margen, el tamaño de
página o los nombres, véase [Configuración](usage/settings.md).
