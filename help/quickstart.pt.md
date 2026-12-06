# Primeiros passos

1. Abra um projeto do QGIS e aproxime a área que deseja imprimir.
2. Clique no botão **Criar um novo layout com base na extensão atual** da barra de ferramentas
   AutoLayoutTool, ou pressione ++ctrl+exclam++.
3. O layout se abre no compositor de layout, pronto para imprimir ou exportar.

O layout contém:

- o mapa, o maior possível dentro das margens (10 mm por padrão), centrado na página;
- a legenda, com as camadas e grupos visíveis (canto inferior esquerdo por padrão);
- a barra de escala, em metros, quilômetros, pés ou milhas conforme o mapa (canto superior direito por
  padrão);
- a seta norte (canto superior esquerdo por padrão).

A página fica em paisagem quando a área é mais larga do que alta, e em retrato caso contrário.

!!! tip "Já existe um layout com o mesmo nome"
    O layout se chama *Layout automático* por padrão. Se já existir um layout com esse nome, o
    AutoLayoutTool pergunta se deve excluí-lo ou criar *Layout automático (1)*.

Para enquadrar o mapa de outra forma, desenhe um retângulo ou use a extensão das camadas: veja
[Criar um layout](usage/create.md). Para mover os elementos ou mudar a margem, o tamanho da página ou os
nomes, veja [Definições](usage/settings.md).
