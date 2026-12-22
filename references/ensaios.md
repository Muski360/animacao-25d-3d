# Calibração local • animação 2,5D e 3D

**Para cenas parecidas com a oficina, comece em Remotion e Three.js.** Use EEVEE quando a atuação precisar de pele, pesos, controle de silhueta ou quando sombras e materiais do plano justificarem a mudança. Comece o final em 32 amostras. Teste 64 em uma janela curta se houver granulação ou instabilidade visível.

## Tempos medidos

Cada clipe dura 8 segundos, com 240 quadros a 30 fps. Máquina de ensaio com Ryzen 5 5600, Radeon RX 7600, 32 GB de RAM e Windows. Blender 5.2.6 LTS, Python 3.11.9, Node 22.22.0, Remotion 4.0.539 e Three.js 0.169.0. O contexto WebGL retornou ANGLE na RX 7600 com Direct3D 11. O diagnóstico padrão do browser não abriu chrome://gpu. Confirmei a placa consultando o contexto gráfico do próprio quadro em uma cópia temporária.

| Cena e orientação | Prévia 360p | Prévia 720p | Final 1080p · 32 | Final 1080p · 64 |
|---|---:|---:|---:|---:|
| Fubá · vertical | 42,37 s | 68,10 s | 187,17 s | 295,56 s |
| Fubá · horizontal | 41,66 s | 71,32 s | 200,85 s | 286,47 s |
| Pupito · vertical | 39,81 s | 63,23 s | 178,11 s | 257,96 s |
| Pupito · horizontal | 37,93 s | 65,52 s | 184,53 s | 270,42 s |

Nos dois exemplos as prévias EEVEE usaram 4 amostras. Em 360p, avalie encenação e espaço. Em 720p, avalie passadas, câmera e leitura. As sombras de quatro amostras ainda têm ruído.

| Oficina do cuco | WebGL 720p | WebGL 1080p | EEVEE 1080p · 32 | EEVEE 1080p · 64 |
|---|---:|---:|---:|---:|
| Vertical | 18,44 s | 20,87 s | 210,29 s | 300,32 s |
| Horizontal | 17,77 s | 21,52 s | 196,45 s | 275,60 s |

No mesmo teste de oficina em Full HD, os tempos médios foram 21,20 s em WebGL e 203,37 s em EEVEE 32. A razão foi de **9,6 vezes**. As geometrias compartilham uma descrição, posições, alvos e áudio. Os materiais, filtros e a luz são específicos de cada motor. No WebGL, o vidro está mais claro e os contornos são mais duros. No EEVEE, as sombras do balcão e das engrenagens são mais suaves. A comparação é de duas entregas utilizáveis com o mesmo roteiro, sem equivalência de shaders ou de amostragem. A câmera web foi conferida também em quadros 360p.

**Orçamento para oito minutos em uma orientação.** Mantendo a complexidade dos testes, 60 clipes semelhantes aos da oficina em WebGL 1080p consumiriam cerca de 21 a 22 minutos. Em EEVEE, a faixa dos três exemplos em 1080p é de 2h58 a 3h30 com 32 amostras ou 4h18 a 5h com 64. São projeções lineares, não medições de um filme completo. Preparação, dublagem, correções, simulações, composição final e exportação adicional têm custo próprio. Renderizar os dois formatos separadamente soma os custos.

## Método e interpretação

A medição web vai do início do processo da CLI até sua saída, com concorrência 2, ANGLE, JPEG 98 e CRF 16. O Blender já estava aberto em modo de lote quando o cronômetro de cada trabalho começou. A passagem completa incluiu PNG, hashes, montagem H.264 e AAC. A cronologia EEVEE registra tempo por quadro. No WebGL há somente tempo total. Não atribua o custo médio por quadro à geração de um único still.

Os cálculos usam uma passagem por condição em máquina de trabalho. Algumas verificações, instalação de dependências e testes de quadros dividiram recursos com a renderização, sobretudo em parte dos ensaios de Fubá, prévias do Pupito e oficina vertical a 32 amostras. O tempo medido é uma referência prática com possíveis picos. Em decisões de compra ou prazo apertado, repita com a máquina livre e meça várias passagens.

Comparando os 240 quadros decodificados por cena e formato, 64 amostras aumentaram em média o tempo até MP4 de 192,90 para 281,06 segundos, cerca de 46%. A diferença absoluta média entre os finais variou de 0,71 a 0,82 em 255 níveis de cinza. O PSNR ficou entre 44,74 e 46,03 dB. Há redução de ruído em algumas penumbras. Em tela pequena o ganho foi discreto. As métricas incluem a compressão e não capturam preferência estética. A variação temporal do resíduo entre versões ficou entre 0,74 e 0,98 nível por pixel. Isso auxilia a localizar divergências, sem garantir ausência de cintilação.

**Troca de fala.** O final “Tenho uma ideia” foi substituído por outra tomada de “De novo?” na cópia de revisão. A faixa de 60 quadros verticais em 1080p levou 10,12 s em WebGL e 49,81 s no EEVEE 32. A mixagem e o mapa compartilhado consumiram juntos 0,55 s. Reconstruir o .blend consumiu 3,05 s adicionais. Os dois arquivos duraram 2 segundos com defasagem medida de 0 ms em relação ao recorte da nova mixagem.

## Falhas que viraram testes

1. **Câmera e escala.** O primeiro enquadramento cortava partes do Fubá. Afastei a câmera, compus H e V separadamente e conferi a posição relativa dos atores. Na oficina, uma travessa cobria o mostrador. Baixei a peça e reposicionei a mão que indica a pista. No quadro 131, a migalha aparece a 49,1% da largura em V e 49,5% em H.
2. **Pés e contato.** A rotação da raiz deslocava os pés do Fubá em até 28,3 mm durante apoio. Compensar a transformação do pai reduziu o desvio medido a 0,00 mm na precisão utilizada. A folga de início e fim do passo do Pupito reduziu o desvio de 5,09 mm para 0,10 mm. A bota está a cerca de 0,87 mm da bola no quadro 156 e o focinho penetra o volume aproximado em 1,59 mm no quadro 159. São testes de pontos e volumes simplificados. O contato exato da malha e a compressão do tecido exigem inspeção própria.
3. **Exercício do convés.** O primeiro ensaio do exemplo base acusou duas janelas com pouco movimento. A primeira correção perdeu fluidez na medição óptica. A versão final usa aproximação óptica e retorno sobre o mesmo eixo, recuo do capitão, reação do guarda e poses de riso. O teste de câmera encontrou um pico de velocidade em cada movimento, sem tremores ou zoom brusco. A fração lenta de 20% ficou acima da faixa de referência de 9% a 17%, com pausa máxima de 3 quadros. O exercício de 120 quadros passou no medidor de movimento e no teste de 135 peças sólidas e dois personagens. O resultado não certifica todas as colisões de cenas futuras.
4. **Áudio.** As marcas de algumas palavras ultrapassavam o áudio em 80 ms. O adaptador limita o fim na mídia decodificada e registra o ajuste. Os 29 inícios de palavra atribuídos aos personagens têm um controle de boca ativo a até dois quadros. Não houve acionamento fora das faixas atribuídas. A correlação entre o MP4 e o respectivo WAV foi de pelo menos 0,9997 nas janelas testadas, com 0 ms de defasagem estimada. Um erro de 100 ms inserido de propósito foi detectado nas três janelas. A verificação avalia transporte e abertura de boca. Fonemas e emoção ainda pedem revisão humana.
5. **Retomada.** Os três arquivos .blend foram reabertos em outra pasta com som empacotado, ações e duas câmeras. O quadro 120 repetiu exatamente os pixels da prévia vertical. Os bytes do PNG variaram por informações externas aos pixels. No Fubá, uma interrupção simulada deixou um PNG inválido, um quadro ausente e uma última linha de registro truncada. O processo refez 1, preservou 120 e gerou 68. Essa verificação usou uma sequência curta. O manifesto de oito minutos foi validado separadamente.

## Limites de uso

Os testes cobrem um robô articulado, um corgi com rig e formas faciais e uma dupla estilizada. O convés adicional mostra a técnica de desenho em cenário espacial. A estrutura suporta outros estilos por autoria de direção, ativos, rigs e luz. Realismo humano, cabelo denso, multidões, tecidos, fluidos, Cycles, outros sistemas operacionais e publicação em plataformas ainda precisam de testes próprios.

A verificação do acionamento cobriu sete intenções positivas e negativas por inspeção da descrição e do encaminhamento. O Codex detectou a instalação. A seleção automática em uma nova conversa não foi medida. Foram executados oito testes do projeto, cinco de voz, um piloto independente de 90 quadros com enquadramento e paleta alterados, uma linha de 14.400 quadros simulada e a validação dos dois formatos dos 24 MP4. A revisão visual usou tiras, recortes e reprodução do comparador. Não houve avaliação subjetiva de cada segundo em todas as 24 versões.

As vozes vieram de material ElevenLabs preexistente, sem nova síntese paga. Há contrato de integração por áudio, alinhamento e controles manuais. Para uma tomada nova, a geração fica a cargo da skill de voz ou do conector autorizado. As cenas de teste têm legendas SRT separadas. O pacote é de uso local e inclui amostras do projeto.



Ver [fontes, licenças e atribuições](fontes.md) e [instruções de execução](execucao.md).
