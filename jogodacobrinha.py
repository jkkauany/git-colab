import pygame
import random

# Inicialização
pygame.init()

# Cores
branco = (255, 255, 255)
preto = (0, 0, 0)
vermelho = (213, 50, 80)
verde = (0, 255, 0)
azul = (50, 153, 213)

# Tela
largura = 600
altura = 400
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption('Jogo da Cobrinha')

clock = pygame.time.Clock()
tamanho_bloco = 10
velocidade = 15

fonte = pygame.font.SysFont("bahnschrift", 25)

def mensagem(msg, cor):
    texto = fonte.render(msg, True, cor)
    tela.blit(texto, [largura / 6, altura / 3])

def jogo():
    fim = False
    perdeu = False

    x = largura / 2
    y = altura / 2

    x_muda = 0
    y_muda = 0

    cobra = []
    tamanho_cobra = 1

    comida_x = round(random.randrange(0, largura - tamanho_bloco) / 10.0) * 10.0
    comida_y = round(random.randrange(0, altura - tamanho_bloco) / 10.0) * 10.0

    while not fim:

        while perdeu:
            tela.fill(azul)
            mensagem("Você perdeu! C-Continuar ou Q-Sair", vermelho)
            pygame.display.update()

            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_q:
                        fim = True
                        perdeu = False
                    if evento.key == pygame.K_c:
                        jogo()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim = True
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    x_muda = -tamanho_bloco
                    y_muda = 0
                elif evento.key == pygame.K_RIGHT:
                    x_muda = tamanho_bloco
                    y_muda = 0
                elif evento.key == pygame.K_UP:
                    y_muda = -tamanho_bloco
                    x_muda = 0
                elif evento.key == pygame.K_DOWN:
                    y_muda = tamanho_bloco
                    x_muda = 0

        if x >= largura or x < 0 or y >= altura or y < 0:
            perdeu = True

        x += x_muda
        y += y_muda
        tela.fill(preto)

        pygame.draw.rect(tela, verde, [comida_x, comida_y, tamanho_bloco, tamanho_bloco])

        cabeca = []
        cabeca.append(x)
        cabeca.append(y)
        cobra.append(cabeca)

        if len(cobra) > tamanho_cobra:
            del cobra[0]

        for segmento in cobra[:-1]:
            if segmento == cabeca:
                perdeu = True

        for segmento in cobra:
            pygame.draw.rect(tela, branco, [segmento[0], segmento[1], tamanho_bloco, tamanho_bloco])

        pygame.display.update()

        if x == comida_x and y == comida_y:
            comida_x = round(random.randrange(0, largura - tamanho_bloco) / 10.0) * 10.0
            comida_y = round(random.randrange(0, altura - tamanho_bloco) / 10.0) * 10.0
            tamanho_cobra += 1

        clock.tick(velocidade)

    pygame.quit()
    quit()

jogo()