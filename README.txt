Sprite Quest (PgZero)

Resumo
------
Sprite Quest é um jogo simples em visão superior (top-down), desenvolvido com PgZero.
O jogador controla um herói usando o mouse e deve evitar inimigos que se movem dentro
de áreas específicas do cenário. O herói possui 3 pontos de vida (HP).

Ao perder toda a vida, o jogo entra no estado de GAME OVER, permitindo reiniciar sem
fechar o programa.

Como executar
-------------
1) Instale o Python e o PgZero:
   pip install pgzero

2) Extraia o projeto e abra o terminal na pasta principal extraída.

3) Entre na pasta do jogo:
   cd sprite_quest

4) Execute o jogo com o comando:
   python -m pgzero game.py

Estrutura do projeto
--------------------
sprite_quest/
  game.py
  images/   (imagens dos sprites e animações)
  sounds/   (efeitos sonoros)
  music/    (música de fundo: bgm.wav)
  README.txt

Controles
---------
Menu:
- Start: inicia o jogo
- Music ON/OFF: liga ou desliga a música
- Exit: fecha o jogo

Durante o jogo:
- Clique com o mouse para mover o personagem
- Evite os inimigos (encostar neles reduz 1 HP)

Game Over:
- Clique em qualquer lugar da tela para recomeçar
- Ou pressione a tecla R

Observações técnicas
--------------------
- O jogo foi desenvolvido utilizando PgZero.
- Apenas as bibliotecas math, random e pygame.Rect são utilizadas.
- A variável screen é fornecida automaticamente pelo PgZero em tempo de execução.
- A música de fundo é carregada a partir da pasta music/.

Objetivo
--------
Sobreviver o maior tempo possível desviando dos inimigos.