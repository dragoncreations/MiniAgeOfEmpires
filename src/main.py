import sys
import pygame
from src.input_handler import InputHandler

def main() -> None:
    # Inicjalizacja pygame
    pygame.init()
    width, height = 1024, 768
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Mini Age of Empires - Inicjalizacja")

    clock = pygame.time.Clock()
    input_handler = InputHandler()

    running = True
    def stop_game() -> None:
        nonlocal running
        running = False

    while running:
        dt = clock.tick(60) / 1000.0
        # 1. Odbieranie zdarzeń wejścia
        input_handler.handle_events(stop_game)

        # Renderowanie tymczasowego tła
        screen.fill((30, 30, 30))
        pygame.display.flip()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()