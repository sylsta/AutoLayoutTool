# Extensão das camadas

Este modo enquadra o mapa em algumas camadas do projeto, por exemplo a sua área de estudo, qualquer que
seja o que o mapa do QGIS mostra.

Clique no botão **extensão das camadas** ![](../assets/button_layers_extent.png){ width=20 } da barra de
ferramentas, ou em **Complementos → AutoLayoutTool → Criar um novo layout com base na extensão das
camadas selecionadas…**. Uma janela lista as camadas do projeto, nos seus grupos.

## Escolher as camadas

- Marque as camadas cuja extensão o mapa deve cobrir. Marcar um grupo marca todas as suas camadas.
- **Marcar todas** e **Desmarcar todas** mudam todas as camadas de uma vez.
- As camadas visíveis ficam marcadas ao abrir a janela, **exceto os serviços online e os tiles** (WMS,
  WMTS, tiles XYZ como o OpenStreetMap, serviços ArcGIS, WCS, WFS, OGC API Features, tiles vetoriais):
  um mapa base muitas vezes cobre o mundo inteiro e daria um mapa do mundo. Ainda assim, você pode marcá-los.
- As camadas sem extensão (camada vazia ou inválida) aparecem em cinza. As tabelas sem geometria não
  são listadas.

O botão **OK** fica disponível assim que pelo menos uma camada estiver marcada.

!!! note "As camadas marcadas servem apenas para enquadrar"
    As camadas marcadas servem apenas para calcular a área do mapa. Como nos outros modos, o mapa e a
    legenda mostram as camadas **visíveis** no QGIS. Uma camada oculta no QGIS pode ser marcada:
    enquadra o mapa, mas não aparece nele.

## Espaço ao redor

**Espaço ao redor (% de cada lado)** acrescenta espaço ao redor das camadas: 5 % (o valor padrão)
acrescenta 5 % da largura à esquerda e à direita, e 5 % da altura em cima e em baixo, para que os
elementos não toquem a moldura do mapa. O valor vai de 0 a 50 %; o último valor usado é memorizado.

## Detalhes

- As camadas em outra projeção são reprojetadas na do projeto antes de combinar as suas extensões. Uma
  camada que não pode ser reprojetada é ignorada, com uma mensagem.
- Um ponto isolado dá uma área de 1 km × 1 km ao seu redor; pontos alinhados dão uma área quadrada.
- Se o projeto não tiver nenhuma camada, ou nenhuma camada com extensão espacial, a janela não abre e
  uma mensagem explica o motivo.
