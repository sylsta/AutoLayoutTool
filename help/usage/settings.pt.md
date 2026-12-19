# Definições

Abra as configurações com o botão **configurações** ![](../assets/button_config.png){ width=20 } da
barra de ferramentas, **Complementos → AutoLayoutTool → Configuração personalizada do AutoLayoutTool**,
ou ++ctrl+"*"++.

## Opções do layout

| Configuração | Padrão | Função |
|---|---|---|
| Seta norte | Canto superior esquerdo | Canto do mapa onde fica a seta norte, ou *Nenhum* |
| Barra de escala | Canto superior direito | Canto da barra de escala, ou *Nenhum* |
| Legenda | Canto inferior esquerdo | Canto da legenda, ou *Nenhum* |
| Título da legenda | Legenda | Título mostrado no topo da legenda |
| Margem (mm) | 10 | Espaço mínimo entre o mapa e a borda da página (de 0 a 200 mm) |
| Nome do layout | Layout automático | Nome dos layouts criados |
| Tamanho do layout | Padrão do QGIS | Tamanho da página (A4, A3, Letter…); *Padrão do QGIS* usa o tamanho que o QGIS dá aos novos layouts, indicado entre parênteses |
| Escala do mapa arredondada | sim | Arredonda a escala para o valor superior: 1:25 000, 1:50 000… O mapa mantém o seu tamanho e mostra um pouco mais do que a área escolhida |
| Legenda limitada ao que o mapa mostra | sim | Oculta os símbolos e as camadas que não são visíveis no mapa |

O título da legenda e o nome do layout padrão são exibidos no idioma do QGIS. Depois de alterados,
são mantidos como foram digitados.

Dois elementos não podem compartilhar um canto: escolher um canto já usado coloca o outro elemento em
*Nenhum*.

Quando a margem não deixa espaço para o mapa no tamanho escolhido, nenhum layout é criado e uma mensagem
avisa.

## Opções da interface

**Mostrar o ícone de configuração na barra de ferramentas** e **Mostrar o ícone de ajuda na barra de
ferramentas** ocultam ou mostram estes dois botões. As entradas do menu continuam disponíveis.

## Salvar as configurações

- **OK** aplica as configurações até o QGIS ser fechado.
- **Salvar valores** as mantém para as sessões seguintes. Ficam no seu perfil do QGIS: as atualizações
  do complemento as mantêm.
- **Restaurar valores padrão** coloca de volta os valores padrão na janela; os valores salvos são removidos
  ao clicar em **OK**, e mantidos se clicar em **Cancelar**.

A janela abre com as configurações em uso, incluindo as aplicadas com **OK** sem salvar;
**Cancelar** não as altera.

## Ajuda visual

O botão **ajuda** ![](../assets/button_help.png){ width=20 } da barra de ferramentas, **Complementos →
AutoLayoutTool → Ajuda visual do AutoLayoutTool** ou ++ctrl+shift+f4++ mostra uma animação do
complemento em funcionamento.

## Ajuda online

**Complementos → AutoLayoutTool → Ajuda online do AutoLayoutTool** abre esta documentação no navegador
web, no idioma do QGIS quando disponível e, caso contrário, em inglês.
A mesma entrada está no menu do QGIS **Ajuda → Complementos → AutoLayoutTool**.
