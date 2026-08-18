import pygame

print('Start')
pygame.init()
window = pygame.display.set_mode(size=(700, 580))
print('end')

print('loop start')
while True:
    # check por todos os eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # comando para fechar a janela
            quit()  # comando para finalizar o pygame
