# Do argumento ao plano

## Escolhas antes da modelagem

Em uma frase, descreva o que alguém quer, o que impede essa ação e a imagem que muda o entendimento do espectador. Para uma explicação, troque o desejo pela pergunta e a consequência pela resposta visual. Um personagem pode escutar e ser decisivo mesmo que outra pessoa execute a ação.

| Campo | Decisão reproduzível |
|---|---|
| Formato e duração | FPS racional, duração em quadros, versões V e H, tipo de publicação e áreas ocupadas pela interface |
| Época e local | Lugar, período, fontes de luz, clima, recursos técnicos, arquitetura, peso e desgaste dos objetos. Marcar anacronismos intencionais |
| Linguagem | Exemplos de paleta, tamanho na tela, textura, sombras, ritmo, recorte e comportamento de câmera. Separar referências de recursos licenciados |
| Identidade | Desenho neutro, altura em metros, relações entre cabeça e tronco, largura dos olhos, cores, direção das marcas, materiais e escala dos acessórios |
| Continuidade | Quem segura cada objeto, lado, orientação, estado, marcas no chão, nível de luz, direção de entrada e saída e fio do olhar |

Ao buscar inspiração no estilo indicado, observe três escalas. Na abertura, faça o cenário estabelecer época e posição. Na escala média, simplifique a figura para ler a intenção do rosto. No detalhe, mostre a causa física que o espectador precisa entender. Transfira os princípios para uma composição original. Se houver apenas capturas, verifique cores, silhuetas e distribuição do espaço. Deixe curvas de movimento como hipótese até testar.

## Fazer cada plano responder ao anterior

1. No quadro neutro, registre qual personagem domina, quem observa e o que precisa ficar livre. Faça uma miniatura com o som desligado. Se a ação exigir uma legenda para ser identificada, reveja a silhueta e o contraste.
2. Ligue cada evento a uma marca de fala ou a um tempo absoluto. Um movimento antecipado pode começar antes da palavra. Defina o instante de leitura, por exemplo a chegada do dedo ao objeto. Ao trocar a voz, recalcule a partir da marca original com o mesmo deslocamento e verifique o tempo físico restante.
3. Mostre preparação, ação, acomodação e reação. Desloque o olhar antes da cabeça e depois deixe o corpo alcançar a pose. Use pausas e olhares assimétricos. Peso muda o tempo de aceleração. Um acessório atrasado sustenta a silhueta após a parada.
4. Planeje cortes com posição na tela, direção e velocidade compatíveis. Se a próxima informação for oculta, permita um pequeno intervalo de expectativa. Filme um retorno à consequência. Em suspense pode ser melhor omitir a reação e guardar o silêncio.
5. Termine com uma comparação da primeira e da última imagem. Um ciclo só faz sentido quando a história admite repetição. Não adicione uma pergunta moral ou promessa de viralização por hábito.

### Exemplo trabalhado • Oficina

| Tempo | Ação | Direção e som |
|---|---|---|
| 0 a 1,44 s | Lia estranha o mecanismo. O mestre mastiga | Plano dos dois, relógio entre eles. “De novo?” |
| 1,44 a 2,95 s | Olhos descem. O braço indica a falha | Acompanhar o gesto, preservando as mãos e a relação com o mostrador |
| 2,95 a 5,24 s | Engrenagens encontram um pedaço de biscoito | Aproximar e desacelerar. Usar o ruído da trava como pontuação |
| 5,24 a 6,61 s | A câmera volta aos rostos | A reação começa ainda durante o recuo. “Tenho uma ideia.” |
| 6,61 a 8 s | O mestre esconde a pista | Terminar no olhar e no movimento da mão |

A oficina é uma cena volumétrica. Hook é o exemplo em desenho sobre fundo 3D. Evite concatenar os dois estilos por acidente.

## Construção e rig

| Tipo | Controles | Teste antes de animar em escala |
|---|---|---|
| Boneco gráfico | Cartão frontal com rotação vertical limitada, roupa curva, cabeça e braços articulados. Iluminação separada do brilho desenhado | Visão lateral, profundidade, sombra com transparência, mãos chegando ao objeto e braço sem inversão |
| Rígido, robô ou móvel | Pivô real em cada junta, limites, hierarquia e alavancas. Use dobradiça, eixo, deslizante ou mecanismo indicado | Teste os extremos. Trave peças indeformáveis. Se um braço extensível for intencional, marque limites |
| Bípede orgânico | Controle de raiz, bacia, coluna, clavículas, mãos, rotação dos pés e alvo de joelho. Separe controles e deformação | Troca de peso, ombro ao erguer o braço, volume nas dobras e posição mundial do pé apoiado |
| Quadrúpede | Ombros e pelve independentes, coluna flexível, pescoço, quatro cadeias com planos de flexão diferentes, orelhas, focinho e cauda | Escolha passada coerente com a espécie. Meça cada apoio, inclinação do focinho e contato com o chão ou brinquedo |
| Criatura, máquina ou objeto incomum | Modele a fonte da propulsão. Para um peixe use flexão em onda, para uma ave sustentação e articulação da asa, para rodas rotação por distância | Desenhe o centro de massa, trajetória e reação ao meio. Valide com referência de movimento antes de extrapolar |

Use malha com topologia que dobre nas articulações. Normalize pesos e confira a malha avaliada. Controle olhos, mandíbula e boca separadamente. Uma cabeça expressiva pode usar poses discretas, formas de boca ou ossos. Em EEVEE a mandíbula de Pupito usa a forma Abrir e o controle Boca. As pernas e o tronco usam pesos. Os controles de apoio comandam a trajetória gravada pelo gerador. Para recalcular a cinemática ao mudar passos, edite o gerador e grave outra revisão.

Mantenha o pé em posição mundial no intervalo de apoio. Transforme o ponto desejado pela inversa da matriz do pai antes de gravar a posição local. Trave a orientação se a sola estiver plana. Durante o balanço dê folga proporcional ao passo, incluindo partida e parada. Para um item carregado, use um ponto de encaixe, preserve a matriz mundial na troca de pai, confira o contato no instante da entrega e o peso nos braços de quem recebe.

## Câmera e luz que conduzem a história

- Faça uma câmera V e outra H. Defina a mesma ação e destino espacial. Ajuste distância, altura e lugar de cada ator. Na vertical, use profundidade e espaços entre silhuetas. Na horizontal, redistribua a ação lateralmente. Se os rostos se encobrem, mude primeiro a marcação e depois a lente.
- Comece com uma margem visual de 8% e área inferior livre para a legenda proposta. Uma figura de corpo inteiro pode ocupar inicialmente 45% a 65% da altura. Esses são valores de composição ajustáveis. Marque planos de detalhe onde o corte de rosto ou membro é deliberado. Confira a interface real de destino.
- Uma aproximação física muda a perspectiva. Um zoom óptico com eixo estável mantém a relação espacial e favorece uma reação em dupla. Anime o logaritmo da ampliação para evitar crescimento desigual. Para um trajeto contínuo use curvas com tangentes coerentes. Para uma parada deliberada use uma curva suave com pico único de velocidade e aceleração zero nas pontas, como 6t⁵ − 15t⁴ + 10t³.
- Exponha o rosto antes de trabalhar o cenário. Defina direção principal, preenchimento, recorte e sombras locais. Reserve os valores mais claros para superfícies que guiam o olhar. Em luz de janela, controle estouro do vidro, contraste nas sobrancelhas, brilho de metal e ruído. Ao trocar de motor, compare com a mesma referência de exibição. Refaça intensidade e resposta tonal.
- Para ilustração, use tinta irregular, roupas com volume, luz e sombra da cena, poses com silhuetas distintas e materiais legíveis no celular. Para realismo, confira anatomia, escala física e reflexão, faça um recorte com Cycles se necessário. Em stop motion, preserve pausas deliberadas, evite interpolação que remova sua cadência.

## Sequências longas e alterações

Use projeto → sequência → plano → revisão → formato → perfil. Grave um manifesto por produção e versões locais por plano. Use primeiro quadro 1 inclusive, último inclusive e segundos absolutos a partir de zero. A conversão é round(segundos × fps) + 1. Em Remotion subtraia 1 para o índice global e subtraia o início da sequência para o índice local. Calcule a partir do relógio global sem arredondar a duração de cada palavra repetidamente.

A 30 fps, oito minutos equivalem a 14.400 quadros por orientação. Divida por ações, mantenha trechos de sobreposição fora da duração entregue e grave simulações com pré-rolagem. Para alterar a duração dos exemplos, alinhe frames e fps dos cues, loops, posições de eventos, câmera e frame_end. No exemplo Web, Root lê a extensão de clockscene.json. O manifesto organiza trabalhos e verifica coerência, sem inventar animação ou retimar clips. Para cada novo plano escreva a direção e seu mapeamento.

Em retomada, confirme mídia e estado de saída da última cena aprovada. Monte com FPS e espaço de cor comuns. Faça um único master de voz para o episódio. Em transições com sobreposição, desconte a duração uma vez. Compare o último indicador de fala e a duração total após decodificar.

