import pygame

# Inicializa pygame e mixer
pygame.init()
pygame.mixer.init()

# Carrega a música
pygame.mixer.music.load("neymar.mp3")

# Toca a música
pygame.mixer.music.play()

# Mantém o programa rodando até a música acabar
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

print("Terminou de tocar!")
pygame.mixer.music.stop