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
- Escala arredondada (1:25 000, 1:50 000…) e legenda limitada ao que o mapa mostra; as duas opções podem
  ser desativadas.
- QGIS 3.0 a 4.99, interface em árabe, chinês, espanhol, francês, grego, inglês, italiano, português e
  russo.

## Como citar

Se você usa o AutoLayoutTool no seu trabalho, cite-o assim:

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

Adicione a versão utilizada. O arquivo [CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) contém todos os metadados de
citação; no GitHub, o botão *Cite this repository* fornece a referência em APA e BibTeX.

Autor: Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
