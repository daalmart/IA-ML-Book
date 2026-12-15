import pygame
import pygame_menu as pm
from run import GameController

pygame.init()

# Screen
WIDTH, HEIGHT = 700, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Standard RGB colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)

def mainFun():
    # 1. Inicializar la imagen de fondo
    imagen_fondo = pm.baseimage.BaseImage(
        image_path='modelBased_sin_ag.png', # Cambia esto por el nombre de tu archivo
        drawing_mode=pm.baseimage.IMAGE_MODE_FILL
    )
    
    # 2. Copiar y modificar el tema
    tema_personalizado = pm.themes.THEME_GREEN_DAVID.copy()
    tema_personalizado.background_color = imagen_fondo

    # 3. Aplicar el tema modificado al menú
    mainMenu = pm.Menu(title="",
                       width=WIDTH,
                       height=HEIGHT,
                       theme=tema_personalizado)

    mainMenu.add.button(title="Settings", font_color=WHITE, background_color=GREEN)
    mainMenu.add.label(title="")
    mainMenu.add.button(title="Exit", action=pm.events.EXIT, font_color=WHITE, background_color=RED)

    mainMenu.mainloop(screen)

if __name__ == "__main__":
    mainFun()
    game = GameController()
    game.startGame()
    while True:
        game.update()