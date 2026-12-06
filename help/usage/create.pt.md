# Criar um layout

O AutoLayoutTool cria um layout a partir de uma área do mapa, escolhida de três formas. O layout é o
mesmo em todos os modos: só muda a área do mapa.

| Botão | Modo | Entrada do menu (**Complementos → AutoLayoutTool**) | Atalho |
|---|---|---|---|
| ![Extensão atual](../assets/button_layout.png){ width=24 } | Extensão atual | Criar um novo layout com base na extensão atual | ++ctrl+exclam++ |
| ![Retângulo](../assets/button_rectangle.png){ width=24 } | Retângulo | *(apenas na barra de ferramentas)* | |
| ![Extensão das camadas](../assets/button_layers_extent.png){ width=24 } | Extensão das camadas | Criar um novo layout com base na extensão das camadas selecionadas… | |

## Extensão atual

O mapa do layout mostra o que o mapa do QGIS mostra. Primeiro aproxime e desloque o mapa do QGIS,
depois clique no botão.

## Retângulo

1. Clique no botão retângulo ![](../assets/button_rectangle.png){ width=20 } da barra de ferramentas:
   ele fica pressionado.
2. No mapa do QGIS, pressione o botão do mouse, arraste e solte: o layout é criado a partir do
   retângulo desenhado.

A ferramenta continua ativa: você pode desenhar vários retângulos seguidos. Clique novamente no botão para
sair dela. Um simples clique, sem arrastar, não desenha nada: o AutoLayoutTool pede para clicar e
arrastar.

## Extensão das camadas

Uma janela lista as camadas do projeto: o mapa do layout cobre a extensão das camadas marcadas, com um
espaço ao redor. Veja [Extensão das camadas](layers.md).

## Conteúdo do layout

- **Página**: o tamanho escolhido nas [configurações](settings.md) (por padrão, o que o QGIS dá aos
  novos layouts), em paisagem quando a área é mais larga do que alta, em retrato caso contrário.
- **Mapa**: o maior possível na página, respeitando a margem em cada lado, e centrado. A margem é exata
  em um eixo e maior no outro, pois o mapa mantém as proporções da área.
- **Legenda**: as camadas visíveis do projeto, nos seus grupos. Os grupos sem camada visível são
  omitidos. A legenda é ancorada pelo seu canto ao canto do mapa: fica dentro do mapa qualquer que seja
  o seu tamanho.
- **Barra de escala**: a sua unidade é escolhida pelo QGIS de acordo com a projeção e a escala do mapa:
  metros ou quilômetros para as projeções métricas e geográficas, pés ou milhas para as imperiais.
- **Seta norte**.

Cada elemento pode ser colocado em outro canto do mapa, ou omitido: veja [Definições](settings.md).

## Nome do layout

O layout recebe o nome escolhido nas configurações (*Layout automático* por padrão). Se já existir um
layout ou um relatório com esse nome, o AutoLayoutTool pergunta o que fazer:

- **Excluir existente**: o layout anterior é substituído;
- **Criar '*nome* (1)'**: o novo layout recebe o primeiro número livre;
- **Cancelar**: nada é criado.
