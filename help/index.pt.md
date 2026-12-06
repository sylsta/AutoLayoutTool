---
hide:
  - navigation
---

# AutoLayoutTool

![Logotipo do AutoLayoutTool](assets/AutoLayoutTool_logo.png){ align=right width=96 }

**AutoLayoutTool** é um complemento do QGIS que cria um layout de impressão com um clique: um mapa da
área escolhida, com uma legenda, uma barra de escala e uma seta norte. O tamanho do mapa é calculado
para ocupar a página dentro das margens, e a orientação da página (retrato ou paisagem) segue a forma da
área.

[Primeiros passos](quickstart.md){ .md-button .md-button--primary }
[Instalação](install.md){ .md-button }

![AutoLayoutTool em ação](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## Três formas de escolher a área

| Modo | Área do mapa |
|---|---|
| Extensão atual | O que o mapa do QGIS mostra |
| Retângulo | Um retângulo desenhado no mapa |
| Extensão das camadas | A extensão das camadas marcadas em uma lista, com um espaço ao redor |

Veja [Criar um layout](usage/create.md) e [Extensão das camadas](usage/layers.md).

## Principais funcionalidades

- Orientação da página escolhida de acordo com a forma da área; tamanho da página tirado das
  configurações ou do tamanho padrão do QGIS.
- Mapa o maior possível dentro das margens, centrado na página.
- Legenda com as camadas e grupos visíveis, barra de escala em uma unidade adequada (m, km, ft, mi), seta
  norte.
- Canto do mapa de cada elemento, título da legenda, margem, nome do layout e tamanho da página
  ajustáveis nas [configurações](usage/settings.md).
- QGIS 3 e QGIS 4, interface em árabe, chinês, espanhol, francês, grego, inglês, italiano, português e
  russo.
