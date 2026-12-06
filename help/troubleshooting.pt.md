# Resolução de problemas

O AutoLayoutTool mostra as suas mensagens na barra de mensagens, acima do mapa. Os detalhes são
escritos no registro do QGIS: **Exibir → Painéis → Mensagens de log**, aba *AutoLayoutTool*. Anexe este
registro a qualquer relatório de erro.

| Mensagem | Causa e solução |
|---|---|
| *Nenhum dado carregado - abortando* | A área do mapa está vazia (nenhuma camada, ou um mapa sem extensão). Carregue uma camada ou aproxime os seus dados. |
| *Clique e arraste no mapa para desenhar um retângulo* | A ferramenta retângulo recebeu um simples clique. Pressione o botão do mouse, arraste e solte. |
| *A margem (… mm) é grande demais para o tamanho da página - abortando* | As margens não deixam espaço para o mapa. Reduza a margem ou escolha uma página maior nas [configurações](usage/settings.md). |
| *Tamanho de página '…' desconhecido - usando o tamanho de página padrão do QGIS* | O tamanho salvo não existe neste QGIS. Escolha novamente um tamanho de página nas configurações. |
| *Nenhuma camada no projeto* / *Nenhuma camada com extensão espacial no projeto* | O modo extensão das camadas precisa de pelo menos uma camada com geometrias. |
| *A camada '…' não pôde ser reprojetada - ignorada* | A camada não pode ser convertida na projeção do projeto; verifique a sua projeção. |
| *Não foi possível calcular uma extensão para as camadas selecionadas* | Nenhuma das camadas marcadas tem uma extensão utilizável. |
| *Falha ao criar o layout: …* | Erro inesperado. Relate-o com o conteúdo do registro. |

## O mapa base dá um mapa do mundo

No modo extensão das camadas, desmarque os serviços online e os tiles (OpenStreetMap, WMS…): a sua
extensão é muitas vezes o mundo inteiro. Estão desmarcados por padrão.

## A legenda lista camadas demais

A legenda mostra as camadas visíveis no QGIS. Oculte as camadas que não deseja antes de criar o layout,
ou edite a legenda no compositor de layout.

## Relatar um erro

Relate os erros no [rastreador de problemas](https://github.com/sylsta/AutoLayoutTool/issues), com a
sua versão do QGIS, os passos para reproduzir o problema e o conteúdo da aba *AutoLayoutTool* do
registro.
