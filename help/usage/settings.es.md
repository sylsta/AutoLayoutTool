# Configuración

Abra la configuración con el botón **configuración** ![](../assets/button_config.png){ width=20 } de la
barra de herramientas, **Complementos → AutoLayoutTool → Configuración personalizada de
AutoLayoutTool**, o ++ctrl+"*"++.

## Opciones de la composición

| Ajuste | Por defecto | Función |
|---|---|---|
| Flecha norte | Esquina superior izquierda | Esquina del mapa donde se coloca la flecha norte, o *Ninguno* |
| Barra de escala | Esquina superior derecha | Esquina de la barra de escala, o *Ninguno* |
| Leyenda | Esquina inferior izquierda | Esquina de la leyenda, o *Ninguno* |
| Título de la leyenda | Leyenda | Título mostrado en la parte superior de la leyenda |
| Margen (mm) | 10 | Espacio mínimo entre el mapa y el borde de la página (de 0 a 200 mm) |
| Nombre de la composición de impresión | Composición automática | Nombre de las composiciones creadas |
| Tamaño del composición de impresión | Predeterminado de QGIS | Tamaño de página (A4, A3, Letter…); *Predeterminado de QGIS* usa el tamaño que QGIS da a las nuevas composiciones, indicado entre paréntesis |
| Escala del mapa redondeada | sí | Redondea la escala al valor superior: 1:25 000, 1:50 000… El mapa conserva su tamaño y muestra un poco más que la zona elegida |
| Leyenda limitada a lo que muestra el mapa | sí | Oculta los símbolos y las capas que no son visibles en el mapa |

El título de la leyenda y el nombre de la composición por defecto se muestran en el idioma de QGIS.
Una vez modificados, se conservan tal como se escribieron.

Dos elementos no pueden compartir una esquina: elegir una esquina ya usada pone el otro elemento en
*Ninguno*.

Cuando el margen no deja espacio para el mapa en el tamaño elegido, no se crea ninguna composición y un
mensaje lo indica.

## Opciones de la interfaz

**Mostrar el icono de configuración en la barra de herramientas** y **Mostrar el icono de ayuda en la
barra de herramientas** ocultan o muestran estos dos botones. Las entradas del menú siguen disponibles.

## Guardar la configuración

- **Aceptar** aplica la configuración hasta que se cierra QGIS.
- **Guardar valores** la conserva para las sesiones siguientes. Se guarda en su perfil de QGIS: las
  actualizaciones del complemento la conservan.
- **Restaurar valores predeterminados** vuelve a poner los valores por defecto en la ventana; los
  valores guardados se eliminan al hacer clic en **Aceptar**, y se conservan si hace clic en
  **Cancelar**.

La ventana se abre con la configuración en uso, incluida la aplicada con **Aceptar** sin guardar;
**Cancelar** no la modifica.

## Ayuda visual

El botón **ayuda** ![](../assets/button_help.png){ width=20 } de la barra de herramientas,
**Complementos → AutoLayoutTool → Ayuda visual de AutoLayoutTool** o ++ctrl+shift+f4++ muestra una
animación del complemento en funcionamiento.

## Ayuda en línea

**Complementos → AutoLayoutTool → Ayuda en línea de AutoLayoutTool** abre esta documentación en el
navegador web, en el idioma de QGIS si está disponible y, si no, en inglés.
La misma entrada está en el menú de QGIS **Ayuda → Complementos → AutoLayoutTool**.
