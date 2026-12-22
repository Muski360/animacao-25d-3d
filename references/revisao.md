# Voz, montagem e auditoria

## Contrato de voz local

A produção pode começar com áudio temporário ou arquivos existentes. Para ElevenLabs, reutilize uma tomada já aprovada quando disponível. Use a [Direção de vozes](../../direcao-de-vozes-elevenlabs/SKILL.md) para elenco, testes controlados e geração solicitada. Em vídeo narrativo falado siga o [fluxo comum](../../direcao-de-vozes-elevenlabs/references/fluxo.md) para gerar cues.json e conferir o projeto. Os comandos e ativos de Oficina abaixo são apenas exemplos locais. Exporte WAV ou MP3 por falante, a identificação da tomada, idioma, versão, texto e dados de alinhamento. Não guarde credenciais no projeto. O script abaixo só lê arquivos locais.

```powershell
& $py -X utf8 "$sk/scripts/voice.py" cases/Oficina-cues.json cases/Oficina
& $py -X utf8 cases/clock.py
Copy-Item cases/clockscene.json Web/src
Copy-Item cases/Oficina.wav Web/assets
```

Recrie o .blend afetado a partir de cases/oficina3.py se o projeto usar EEVEE. Para outros personagens altere o controle correspondente. O exemplo abaixo substitui a forma automática por boca fechada por dois quadros. O diretório de saída já deve existir.

```json
{
 "fps":30, "frames":240, "source":"Exemplo local",
 "clips":[
  {"actor":"Lia","file":"lia.wav","take":"r03","at":0.44,"in":0,"out":0.72,
   "words":[{"text":"De","start":0,"end":0.16},{"text":"novo?","start":0.32,"end":0.72}]},
  {"file":"tique.wav","at":3.2,"peak":0.11}
 ],
 "controls":{"Lia":[{"first":22,"last":23,"open":0,"round":0}]}
}
```

- at é o início do recorte na montagem em segundos. in, out, start e end são segundos no arquivo fonte do falante. Se receber letras com tempos, reúna caracteres da mesma palavra e preserve a primeira entrada e a última saída. Se uma marca ultrapassar o áudio decodificado, corrija, registre e ouça a borda. Nunca estique a voz silenciosamente.
- Um clip sem actor fornece narração fora de quadro ou efeitos e mantém a boca parada. Sem words, há apenas intensidade. Mantenha uma faixa por falante. Para sobreposição com o mesmo ator, prepare o stem antes. A saída do utilitário é mono a 48 kHz, PCM de 16 bits, uma lista de controles por quadro e SRT por trecho. Para trilha estéreo multicanal, mantenha stems em separado e faça a mixagem antes de multiplexar.
- mouth contém pares [abertura, arredondamento]. A estimativa usa volume, intervalos e uma aproximação ortográfica. Inspecione /p b m/ fechados, /o u/ arredondados, /a/ abertos, dentes, pausa e respiração. Se houver alinhamento fonético, converta visemas para controls, com first e last inclusivos a partir de 1. Mais canais faciais exigem ampliar o mapeamento do rig. Os valores manuais têm prioridade. Preserve a decisão em JSON.
- Faça legenda a partir da fala efetivamente ouvida. Separe pausas, limite linhas à zona segura, evite oclusão de mãos, rostos e evidências. Revise tempos e texto em cada orientação. Use música e ambientes para situar a ação e priorize a inteligibilidade. Verifique pico verdadeiro, ruído, respiração e loudness no master. Nenhuma normalização simples substitui essa escuta.
- Ao trocar uma tomada, recalcule marcas em project.json e o início de cada gesto, áudio mestre, legenda e bocas dependentes. Renderize o intervalo que mudou com margem para os dois lados. Revalide a junção em velocidade real.

## Mudanças de interpretação

Siga as [transições de interpretação](../../direcao-de-vozes-elevenlabs/references/interpretacao.md). Escute a fala inteira antes de marcar a mudança. Vincule o gesto à palavra ou respiração real e deixe espaço para a reação. Uma tag não ocupa tempo na linha de edição. Use somente as palavras audíveis em `words` e no SRT. Não anime uma boca para a narração fora de quadro.

Confira a projeção antes e depois da virada, primeiro com voz isolada e depois na mixagem. Se a voz cair para sussurro ou perder clareza sem pedido explícito, reveja a tomada na direção de voz. Se a música encobrir uma fala clara, ajuste a música. Não corrija a atuação trocando o narrador.

## O que verificar

| Evidência | Critério inicial e reparo |
|---|---|
| Manifesto | check testa sequência, duração, IDs, referências declaradas, entrada/saída, câmeras V/H, luz, som e marcas. Confirme separadamente existência dos arquivos e valores do rig |
| Escala | Meça em pose neutra largura/altura da cabeça, membros, acessórios e proporção entre atores no mesmo plano do chão. Sinalize variação não prevista de 2% como ponto de revisão. Para mudança de distância, compare em unidades mundiais e reprojecte. A escala de tela pode mudar sem mudar a anatomia |
| Oclusão e contato | Registre juntas, olhos, sola e mãos antes, durante e depois do contato. Projete com a câmera avaliada. Use máscara de objeto ou raios para confirmar visibilidade. A projeção de um pivô não detecta objetos à frente. Compare diferença em milímetros com tamanho do objeto e folga da malha |
| Atuação e lente | Separe câmera imóvel, cenário sem atores e composição completa se necessário. Analise velocidade por movimento, microinversões e costuras. Compare as posições entre formatos e confira em tela pequena |
| Fala e transporte | Alvo inicial de até dois quadros nas marcas de fala e um quadro entre durações das faixas. Compare o master decodificado com o MP4. Correlação de áudio não mede articulação nem emoção |

Para EEVEE use watch no trabalho. Cada linha de frames.jsonl entrega pontos em [x normalizado, y normalizado, profundidade, X mundial, Y mundial, Z mundial]. A origem de tela é inferior esquerda. Valores fora de 0 a 1 ou profundidade negativa exigem justificativa no instante em que o ponto deve estar visível. Para planos com zoom, liste individualmente o intervalo de leitura de cada personagem e objeto.

## Testes reproduzíveis

```powershell
& $py -X utf8 "$sk/scripts/test_voice.py"
& $py -X utf8 "$sk/scripts/review.py" results/V720.mp4 --frames 240 --fps 30 --size 720x1280 --reference cases/Oficina.wav
& $py -X utf8 "$sk/references/winklore/checks/still_frame.py" results/Hook.mp4
& $py -X utf8 "$sk/references/winklore/checks/smooth_camera.py" results/Hook.mp4
```

O último par supõe que o exercício Hook foi renderizado. Os medidores originais são calibrados em ganchos verticais. still_frame redimensiona para 135 × 240. Trate as metas originais como comparáveis em 9:16 a 30 fps e densidade semelhante. A análise de fluxo óptico pode seguir uma mão ou confundir paralaxe com tremor. Para H ou outro estilo, crie uma base de referências do mesmo formato. Use review.py, que conserva a proporção, e compare curvas, velocidade relativa ao lado curto e quadros antes de condenar uma pausa.

review.py percorre todos os quadros e gera .qa.json e uma folha .jpg. Detecta dimensões, contagem, duração, quadros escuros, possível pausa e mudanças bruscas. Use --mask 0.2 para ignorar legendas inferiores apenas no cálculo de movimento. Com --reference, mede defasagem por correlação cruzada em até três janelas. Silêncio ou baixa correlação exigem outra janela ou conferência de forma de onda. Confira o vídeo em velocidade normal e lenta, nos dois sentidos em torno de uma falha. Registre se a revisão teve apenas tiras de quadros em vez de reprodução contínua.

## Registro mínimo

```text
ID / revisão / formato / contexto / quadro
Esperado e medido
Causa e correção na fonte
Arquivo anterior / novo arquivo / teste repetido
Resultado, ressalva, próxima ação
```

Preserve as evidências de cada exceção. Para duração longa, recalcule orçamento com média, mediana e p95 dos quadros quentes, primeira inicialização, montagem, tempo de revisão e espaço em disco. Multiplique por orientações e revisões realmente necessárias. Cronometre uma cena difícil na máquina disponível antes de prometer prazo.

