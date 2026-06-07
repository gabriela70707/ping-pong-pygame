import pygame
pygame.init()

# Configurações da janela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Ping Pong")

clock = pygame.time.Clock()

# Fonte para exibir o placar
fonte = pygame.font.SysFont("Arial", 48, bold=True)
fonte_pequena = pygame.font.SysFont("Arial", 22)

# Posição inicial da bola (centro da tela)
bola_x = 400
bola_y = 300
vel_x = 5
vel_y = 5

# Altura inicial das raquetes
ALTURA_RAQUETE = 100
y1 = 250
y2 = 250

# Placar dos jogadores
pontos1 = 0
pontos2 = 0

rodando = True
while rodando:
    clock.tick(60)

    # Verifica eventos (fechar janela, etc.)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Leitura das teclas pressionadas
    teclas = pygame.key.get_pressed()

    # Movimento da raquete do jogador 1 (W/S)
    if teclas[pygame.K_w]:
        y1 -= 5
    if teclas[pygame.K_s]:
        y1 += 5

    # Movimento da raquete do jogador 2 (setas ↑/↓)
    if teclas[pygame.K_UP]:
        y2 -= 5
    if teclas[pygame.K_DOWN]:
        y2 += 5

    # Impede que as raquetes saiam da tela
    y1 = max(0, min(ALTURA - ALTURA_RAQUETE, y1))
    y2 = max(0, min(ALTURA - ALTURA_RAQUETE, y2))

    # Movimentação da bola
    bola_x += vel_x
    bola_y += vel_y

    # Colisão da bola com as paredes (cima e baixo)
    if bola_y <= 0 or bola_y >= ALTURA:
        vel_y *= -1

    # Colisão da bola com as raquetes
    if bola_x <= 50 and y1 <= bola_y <= y1 + ALTURA_RAQUETE:
        vel_x *= -1
    if bola_x >= 750 and y2 <= bola_y <= y2 + ALTURA_RAQUETE:
        vel_x *= -1

    # Ponto para o jogador 2 (bola saiu pelo lado esquerdo)
    if bola_x < 0:
        pontos2 += 1
        bola_x = 400
        bola_y = 300

    # Ponto para o jogador 1 (bola saiu pelo lado direito)
    if bola_x > LARGURA:
        pontos1 += 1
        bola_x = 400
        bola_y = 300

    # --- Desenho ---

    # Fundo azul escuro
    tela.fill((15, 30, 80))

    # Linha central tracejada
    for i in range(0, ALTURA, 30):
        pygame.draw.rect(tela, (255, 255, 255, 80), (LARGURA // 2 - 2, i, 4, 18))

    # Raquete do jogador 1 (ciano) e jogador 2 (magenta)
    pygame.draw.rect(tela, (0, 255, 255), (30, y1, 15, ALTURA_RAQUETE))
    pygame.draw.rect(tela, (255, 0, 255), (755, y2, 15, ALTURA_RAQUETE))

    # Bola
    pygame.draw.circle(tela, (255, 255, 255), (bola_x, bola_y), 10)

    # Placar do jogador 1 (lado esquerdo)
    texto_p1 = fonte.render(str(pontos1), True, (0, 255, 255))
    tela.blit(texto_p1, (LARGURA // 2 - 80 - texto_p1.get_width(), 20))

    # Placar do jogador 2 (lado direito)
    texto_p2 = fonte.render(str(pontos2), True, (255, 0, 255))
    tela.blit(texto_p2, (LARGURA // 2 + 80, 20))

    # Controles na parte inferior
    dica = fonte_pequena.render("J1: W/S   |   J2: ↑/↓", True, (180, 180, 180))
    tela.blit(dica, (LARGURA // 2 - dica.get_width() // 2, ALTURA - 30))

    pygame.display.update()

pygame.quit()