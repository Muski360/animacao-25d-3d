# Produzir em uma pasta nova

Use o diretório que contém SKILL.md como raiz da skill. No Windows, o PowerShell abaixo funciona com Python 3.11, Node 22 e FFmpeg no PATH. Em outro sistema adapte caminhos do ambiente virtual e binários. Apenas a rota EEVEE usa Blender. O MCP é uma opção para inspecionar uma cena aberta. Os testes usam a linha de comando para preservar o arquivo aberto.

## Começo rápido

```powershell
$sk = "$HOME/.codex/skills/animacao-25d-3d"
python -m venv .venv
$py = (Resolve-Path .venv/Scripts/python.exe).Path
& $py -m pip install -r "$sk/requirements.txt"
& $py "$sk/scripts/project.py" doctor
& $py -X utf8 "$sk/scripts/test_project.py"
& $py "$sk/scripts/project.py" init Piloto --mode web
Set-Location Piloto
& $py "$sk/scripts/project.py" check project.json --out timetable.json
```

Escolha web, blender ou all no init. A pasta de destino deve ser nova. O doctor mostra caminhos e espaço livre. Se faltar FFmpeg com libx264, AAC ou ffprobe, instale-os antes da montagem. NumPy prepara áudio. OpenCV lê os vídeos. Pillow e PyYAML apoiam inspeções e validação. As versões em requirements.txt reproduzem os ensaios. Use um ambiente separado para evitar conflito com OpenCV já instalado.

## Remotion e Three.js

Dentro do projeto, instale exatamente o lockfile. A primeira execução pode baixar o navegador headless. Componha em Web/src. Use as dimensões e os quadros de cada composição exibida pela CLI.

```powershell
Push-Location Web
npm.cmd ci --ignore-scripts --no-fund --no-audit
& ./node_modules/.bin/tsc.cmd --noEmit
npm.cmd run collisions
& ./node_modules/.bin/remotion.cmd compositions src/index.ts
Pop-Location
& $py "$sk/scripts/web.py" Web OficinaV results/V720.mp4 --short-side 720
& $py "$sk/scripts/web.py" Web OficinaH results/H1080.mp4 --short-side 1080
& $py "$sk/scripts/review.py" results/V720.mp4 --size 720x1280 --fps 30 --frames 240 --reference cases/Oficina.wav
```

- Em Web, npm.cmd run studio abre o editor. Hook é o exercício gráfico de quatro segundos. OficinaV e OficinaH usam o mesmo cenário e duas câmeras. Os scripts npm preview e render herdados apontam apenas para Hook. O teste collisions verifica a geometria declarada em Hook. Para outros planos, adapte os colisores e pontos de contato.
- Para uso no Linux escolha o executável npm da plataforma. Comece com ANGLE na máquina testada. Se o navegador local exigir, teste --gl egl ou --gl swangle. Confira se há imagem, sombras e textura. Execute remotion gpu pelo binário local ou registre o renderizador do próprio contexto WebGL em um quadro de diagnóstico. Aceleração da cena e codificação são etapas diferentes.
- Para revisão de dois segundos, inclua --range 180-239 a 30 fps. Remotion conta de zero. --props recebe o caminho de um JSON, por exemplo {"audio":"Outra.wav"} com a mídia dentro de Web/assets. --native é o lado curto da composição base. O render gera um arquivo .run.json. Escolha um destino novo para cada revisão.
- Para atualizar a direção comum, edite cases/clock.py e recrie clockscene.json com o Python do projeto. Copie o JSON para Web/src e Oficina.wav para Web/assets. Para trabalhar só na web, nenhuma cena .blend é necessária. A função de quadro deve atribuir todos os estados variáveis, mesmo ao pular para trás no editor. Evite relógio de parede, incrementos por tick e aleatoriedade sem semente.

## Blender EEVEE

Em uma pasta criada com --mode blender ou all, use o caminho local do Blender 5.2.6 LTS testado. Configure BLENDER_BIN com o executável ou use blender no PATH. Execute os construtores em processo separado. Eles carregam uma cena vazia e salvam com o nome do exemplo. Preserve edições manuais em outro arquivo.

```powershell
$bl = if ($env:BLENDER_BIN) { $env:BLENDER_BIN } else { "blender" }
& $py "$sk/scripts/project.py" doctor --blender $bl
& $bl -b --factory-startup --python-exit-code 1 -P cases/pupito3.py
& $bl -b cases/Pupito.blend --python-exit-code 1 -P "$sk/scripts/eevee.py" -- cases/Pupito-preview.json
```

Substitua pupito3.py por fuba3.py ou oficina3.py para os demais exemplos. Preserve base.py e common.py juntos. Os construtores usam trechos de base.py delimitados por marcadores. Se mudar esses marcadores, atualize cada construtor. A fonte Arial Black é opcional e o fallback muda a largura das placas. Os .blend prontos abrem diretamente. Para ver a composição H escolha a câmera Horizontal e a resolução 1920 × 1080. Os scripts fazem as duas operações automaticamente.

### Um trabalho por revisão

Copie o arquivo de trabalho para cases/teste.json. Este exemplo cria dois MP4 em outra pasta, sem substituir anteriores.

```json
{
  "name":"Pupito_r2",
  "out":"../results/r2",
  "revision":2,
  "audio":"Pupito.wav",
  "cameras":{"V":"Vertical","H":"Horizontal"},
  "jobs":[["V",720],["H",32]],
  "profiles":{"prova":[540,8]},
  "watch":["Trufa","Bola"]
}
```

```powershell
& $bl -b cases/Pupito.blend --python-exit-code 1 -P "$sk/scripts/eevee.py" -- cases/teste.json
```

Os perfis 360 e 720 aplicam quatro amostras. Os perfis 32 e 64 produzem 1080p. profiles aceita lado curto em pixels e amostras. Mantenha dimensões pares e proporção 9:16 ou 16:9. Em jobs, use o nome do perfil ou o número. Retire audio para render mudo. Em uma faixa parcial, ajuste audio_offset em segundos para a posição inicial na mixagem. Para quadros isolados use "frames":[1,60,120]. Nesse modo saem PNG e registros, sem MP4.

Ao retomar, repita o comando com o mesmo arquivo. O script confere configuração, hash do .blend e hash por PNG. Alterações em recursos externos, luzes controladas por scripts, caches, ajustes de cor e código exigem nova revisão e diretório. Mantenha uma cópia do projeto por plano para invalidar só a parte afetada. Para editar apenas som, guarde os PNG, revise a dependência de bocas e gestos e gere uma nova montagem. Evite executar dois trabalhos no mesmo destino. O script força a câmera indicada, renderiza a cena 3D e ignora a montagem VSE. Com cortes via marcadores, divida por plano antes. Use FFmpeg para montagem e aprovação do áudio.

## Exemplos de pedido

1. “Use $animacao-25d-3d para um curta de 22 s com ilustrações no convés de um barco a vapor de 1890. Revele a causa do apito com uma aproximação. Entregue 9:16 sem Blender.”
2. “Dirija uma quadrúpede que hesita antes de pegar uma carta. Quero .blend, rig e os testes de apoio em 16:9, com um segundo enquadramento vertical.”
3. “Audite a continuidade dos objetos nesta sequência. Compare o instante de contato com o efeito sonoro, sem sobrescrever o vídeo.”

