import pygame, random
#Jogo simples de desviar de inimigos.
#criado para teste de conhecimento em python e pygame.
 
#inicializa jogo
pygame.init()
largura, altura = 400, 400
tela = pygame.display.set_mode((largura, altura))
relogio = pygame.time.Clock()

jogador = pygame.Rect(largura//2 - 15, altura - 30, 30, 30) # jogador
inimigos = [] #inimigos

#loop principal
rodando = True
frames = 0

while rodando:
    frames += 1 # contador de frames
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    
    if random.randint(1, 10) == 1:
        inimigos.append(pygame.Rect(random.randint(0, largura - 30), 0, 30, 30)) # cria inimigos aleatoriamente

    
    for inimigo in inimigos:
        inimigo.y += 5
        if frames > 30 and inimigo.colliderect(jogador): # colisão
            
            rodando = False

    inimigos = [inimigo for inimigo in inimigos if inimigo.y < altura] # remove inimigos fora da tela

    # controle do jogador
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]: 
        jogador.x -= 5
    if teclas[pygame.K_RIGHT]: 
        jogador.x += 5
    
    #limite de jogador na tela
    if jogador.x < 0:
        jogador.x = 0
    if jogador.x > largura - jogador.width:
        jogador.x = largura - jogador.width

    tela.fill((30, 30, 30)) # fundo de tela
    pygame.draw.rect(tela, (200, 15, 120), jogador) #desenho do jogador
    
    for inimigo in inimigos: # desenho dos inimigos
        pygame.draw.rect(tela, (15, 200, 120), inimigo)

    pygame.display.flip() # atualiza a tela
    relogio.tick(30) # limita quadros por segundo

pygame.quit()
