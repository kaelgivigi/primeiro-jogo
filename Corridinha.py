import pygame
from pygame.locals import *
from sys import exit
from random import randint

pygame.init()
pygame.mixer.init() #inicializa o mixer para tocar sons

pygame.mixer.music.set_volume(0.3) #ajusta o volume da música de fundo
musica_fundo = pygame.mixer.music.load('fundoheavy.mp3')
pygame.mixer.music.play(-1) #toca a música em loop

barulho_colisao = pygame.mixer.Sound('batida.wav') #carrega o som da colisão
barulho_colisao.set_volume(0.5) #ajusta o volume do som da colisão

        #tela
largura = 420
altura = 720
x = 200
y = 600

x_linha = 0
y_linha = 0 

x_verm = randint(60, 360)
y_verm = randint(60, 660) # posição aleatória do retângulo vermelho, para o jogo ficar mais dinâmico

x_azul = randint(60, 360)
y_azul = randint(60, 660) # posição aleatória do retângulo azul, para o jogo ficar mais dinâmico

pontos = 0
fonte = pygame.font.SysFont('helvetica', 30, True, False) #texto, tamanho, negrito, itálico
fonte2 = pygame.font.SysFont('helvetica', 20, True, False) #texto, tamanho, negrito, itálico
game_over = False

tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption('Corridinha') #título da janela do jogo
relogio = pygame.time.Clock() #preset do fps

y_fogo = 0

particulas = []

velocidade_inimigo = 6 + pontos // 5  # Aumenta a velocidade dos inimigos a cada 5 pontos

recorde = 0

for i in range(30):
    particulas.append([randint(0, largura), randint(0, altura)])

        #loop
while True:
    relogio.tick(120) #fps
    tela.fill((194,178,128)) #areia canto
    
    
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
    teclas = pygame.key.get_pressed() #captura as teclas pressionadas

    if not game_over:
        # Movimento
        

        if teclas[K_a]:
            x -= 5
        if teclas[K_d]:
            x += 5
        if teclas[K_w]:
            y -= 5
        if teclas[K_s]:
            y += 5

        if x < 40:
            x = 40
        if x > largura - 60:
            x = largura - 60
        if y < 40:
            y = 40
        if y > altura - 40:
            y = altura - 40

        if pontos < 0:
            game_over = True  
            pygame.mixer.music.stop() #para a música de fundo quando o jogo termina

    #cenário
    pygame.draw.rect(tela, (50, 50, 50), (40, 0, 340, altura)) #pista cinza
    for i in range(0, altura, 60):
        pygame.draw.rect(tela, (255,255,255), (x_linha + 380, y_linha + i, 20, 30)) #canteiro direito
        pygame.draw.rect(tela, (255,255,255), (x_linha + 20, y_linha + i, 20, 30)) #canteiro esquerdo
    for i in range(0, altura, 80):
        pygame.draw.rect(tela, (255,255,255), (205, y_linha + i, 10, 40))
       
    y_azul += velocidade_inimigo
    y_verm += velocidade_inimigo

    if y_verm > altura:
        y_verm = -40
        x_verm = randint(60, 360)

    if y_azul > altura:
        y_azul = -40
        x_azul = randint(60, 360)


    ret_preto = pygame.draw.rect(tela, (0, 0, 0), (x, y, 20, 40))
    ret_verm = pygame.draw.rect(tela, (255, 0, 0), (x_verm, y_verm, 20, 40))
    ret_azul = pygame.draw.rect(tela, (0, 0, 155), (x_azul, y_azul, 20, 40))
    # Movimento da linha  (cenário)
    y_linha += 8
    if y_linha >= 80:
        y_linha = 0
    
    #colisão
    if ret_preto.colliderect(ret_verm):
       x_verm = randint(60, 360)
       y_verm = randint(60, 660)    
       pontos = pontos + 1  
       barulho_colisao.play() #toca o som da colisão
    
    if ret_preto.colliderect(ret_azul):
       x_azul = randint(60, 360)
       y_azul = randint(60, 660)    
       game_over = True
       barulho_colisao.play() #toca o som da colisão
    
    for i in range(60):
        cor = (120 + i//2, 20, 0)
        pygame.draw.line(tela, cor, (0, i), (largura, i))  # céu 
    
    for p in particulas: #desenha as partículas de poeira
        pygame.draw.circle(tela, (150,150,150), p, 2)
        p[1] += 4
        if p[1] > altura:
            p[0] = randint(0, largura)
            p[1] = 0
    

    if game_over:
        mensagem1 = 'Game Over'
        texto_formatado = fonte.render(mensagem1, True, (255, 0, 0)) #renderiza o texto, antialiasing, cor
        tela.blit(texto_formatado, (130, 380)) #desenha o texto

        mensagem2 = 'Pressione Espaço para Reiniciar'
        texto_formatado = fonte2.render(mensagem2, True, (255, 0, 0)) #renderiza o texto, antialiasing, cor
        tela.blit(texto_formatado, (60, 420)) #desenha o texto

        if pontos > recorde:
            recorde = pontos  # Atualiza o recorde se a pontuação atual for maior
            
        mensagem3 = f'Recorde: {recorde}'
        texto_formatado = fonte2.render(mensagem3, True, (0, 0, 0)) #renderiza o texto, antialiasing, cor
        tela.blit(texto_formatado, (150, 460)) #desenha o texto

        if teclas[K_SPACE]:
            pontos = 0
            x = 200
            y = 600
            game_over = False
            pygame.mixer.music.play(-1) #reinicia a música de fundo quando o jogo é reiniciado

      
    
    mensagem = f'Destruição: {pontos}'
    texto_formatado = fonte.render(mensagem, True, (0, 0, 0)) #renderiza o texto, antialiasing, cor
    tela.blit(texto_formatado, (110, 10)) #desenha o texto na tela

    pygame.display.update()  #atualiza a tela do jogo
