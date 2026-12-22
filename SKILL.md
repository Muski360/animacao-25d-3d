---
name: animacao-25d-3d
description: Produza, dirija, renderize ou audite vídeos animados 2,5D com personagens gráficos em cenário 3D, animação 3D completa, curtas narrados com zoom guiado pela ação, rigs e sincronização labial. Use para estilo RicksClips, WinkLore, Remotion com Three.js, cenas WebGL ou Blender EEVEE, verticais ou horizontais, de qualquer duração. Integre ideia, roteiro, vozes ElevenLabs e vídeo animado. Encaminhe pedidos só de história ou voz à especialidade correspondente. Respeite a escolha explícita de outra skill de recortes 2,5D.
---

# Animação 2,5D e 3D

Comece pela ação que o espectador deve perceber. Faça uma versão original, com presença física, intenção de personagem e uma consequência visível. O projeto de partida é a adaptação autorizada pelo [MIT do WinkLore](LICENSE-WinkLore.txt). Use o método de direção como base, preservando os créditos. Mantenha este diretório intacto ao criar cada produção.

## Escolha antes de construir

1. Identifique objetivo, idade do público, duração, formatos, estilo, época, referência, ativos, áudio e restrições. Reaproveite informações dadas. Em modo lote, reúna as dúvidas imprescindíveis em um envio. Decida detalhes reversíveis e relate as escolhas. Se a tarefa for uma auditoria, trabalhe em cópia, sem alterar originais.
2. Para vídeo narrativo, leia o [fluxo integrado](../direcao-de-vozes-elevenlabs/references/fluxo.md). Se a entrada é uma ideia, use o [Motor de histórias](../motor-de-historias/SKILL.md) antes dos planos. Aproveite roteiro e cenas existentes. Para narração ou diálogo, leia [Direção de vozes](../direcao-de-vozes-elevenlabs/SKILL.md) antes de escolher vozes. Continue do ponto já concluído até a entrega solicitada. Pare no roteiro ou áudio se esse for o pedido. Preserve o fluxo legado Sen Yapardın quando solicitado.
3. Para narração acelerada com figuras desenhadas num cenário espacial, comece por **WebGL**. O projeto Web funciona sem Blender. Para foco em pele, pesos, pelos, animação de quadrúpedes, sombras complexas ou entrega .blend, prefira **Blender**. Para misturar, use um mesmo mapa de direção em ambas as rotas ou exporte um GLB validado. No mesmo plano, fixe um renderizador final. Compare um trecho de maior risco quando a decisão for incerta.
4. Leia [execução](references/execucao.md) para iniciar uma pasta limpa e escolher dependências. Consulte [direção](references/direcao.md) ao planejar e [som e revisão](references/revisao.md) antes de animar a fala e exportar. Veja [ensaios](references/ensaios.md) para custos e ressalvas.

## Método de produção

### 1. Medir e planejar

- Inspecione referências permitidas, quadros e palavras-chave. Separe observação, hipótese e escolha. Meça duração, proporção, mudança de foco, tempo entre ações, luz e contraste. Sem vídeo, marque o que um quadro estático não permite concluir.
- Prepare uma folha por sequência com os modelos [ONE_SHEET](references/winklore/templates/ONE_SHEET.md) e [DIRECTION](references/winklore/templates/DIRECTION.md). Liste início e fim, palavra, quem age, desejo, alvo, quem reage, gesto, câmera V/H, som, continuidade. Mostre o problema em ação. Antecipar o final e usar dilema são opções quando ajudam a história.
- Defina o manifesto project.json. Use IDs estáveis, versões de elenco, cenário e objetos, estados de entrada e saída, mudanças justificadas, luz, som, transição, câmeras e marcas. Valide antes de distribuir trabalho. A lista de planos orienta a autoria. O gerador de exemplo reproduz sua própria cena. Escreva a direção específica de cada novo pedido.
- Fixe uma escala real, proporções, paleta, lente de referência e vistas neutras. Selecione um trecho piloto que inclua um contato, uma expressão e uma mudança de foco. Teste primeiro nesse trecho.

### 2. Construir o mundo e as atuações

- Construa o cenário uma vez. Dê ao lugar uma história visual própria e coerente com a época. Modele o detalhe necessário ao plano mais fechado. Organize ativos reutilizáveis, colisores, caminhos, luzes e zonas de atuação separadamente. Fixe sementes e amostre o tempo por quadro.
- Para o estilo gráfico do WinkLore, leia [método original](references/winklore/METHOD.md), [parâmetros](references/winklore/reference/STYLE_NUMBERS.md) e o exemplo Hook em Web/src. Preserve contorno, volume aparente da roupa, cabeça dirigida, variação de poses, luz local, brilho desenhado e sombras de contato. Oficina mostra uma alternativa volumétrica compartilhada com o EEVEE. Crie rostos, trajes e ações próprios.
- Escolha pivôs rígidos ou malha deformável de acordo com a anatomia. Teste amplitude, silhueta, rotação, contatos e perfil antes de animar o diálogo. Faça poses-chave de intenção, antecipação, ação e acomodação. Dê ao ouvinte uma reação antes da próxima fala. Desloque sutilmente o tempo de olhos, cabeça, tronco, mãos e acessórios.
- Bloqueie planos sem detalhes, confira o ritmo com voz provisória, troque pela tomada aprovada e refaça os gestos afetados. Confira a atuação com câmera travada. Um rosto que escuta pode sustentar uma pausa.

### 3. Dirigir atenção, luz e áudio

- Comece com espaço ao redor da figura. Deixe o olhar, a ponta de um objeto ou o som conduzir uma aproximação. Chegue ao alvo a tempo de ler o detalhe. Volte para a consequência. Use curvas contínuas e evite tremor artificial. Faça outra composição para a segunda orientação.
- Coloque contraluz ou contraste suficiente para separar a silhueta, sombras coerentes sob pés e ferramentas e luz motivada por janelas ou luminárias. Teste materiais na distância final.
- Para obra falada, preserve tomadas aprovadas e o narrador universal definido na Direção de vozes. Sincronize as mudanças de interpretação pelo áudio ouvido. Exclua as tags de legendas e marcas de boca. Execute a validação integrada de produção antes da renderização final. Atualize gestos, bocas, efeitos, legendas e cortes pelos tempos do áudio real. Confira início, meio e fim. Se a voz faltar, avance no bloqueio e deixe explícito o que falta antes de chamar o vídeo de final.

### 4. Revisar e entregar

1. Renderize poses críticas em 360p, depois um trecho contínuo 720p, depois o final escolhido. Para EEVEE, comece com 4, 4 e 32 amostras e aumente para 64 se houver ganho perceptível. WebGL usa outro antisserrilhamento. Não declare equivalência entre suas amostras.
2. Rode verificação de mídia e controles de movimento. Confira colisões, trajetória, escala, cortes, lábios e leitura em movimento e em quadros. Use a [lista original](references/winklore/reference/GATE.md) no perfil gráfico e registre adaptações por formato. Separe falhas, exceções justificadas e itens ainda sem evidência.
3. Registre problema, quadro, causa, evidência anterior e correção em NOTES.md. Corrija na fonte, invalide os resultados afetados e repita o teste. Evite refazer planos que não mudaram.
4. Reabra os projetos numa pasta limpa. Entregue apenas o escopo pedido, com links para MP4, projeto editável, mídia local, voz e marcações, manifesto, versões, dependências, instruções e resultados. Inclua tempos observados, limitações reais e condições de reprodução. Preserve a atribuição do código e as licenças dos recursos.

