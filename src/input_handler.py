import pygame
from typing import Tuple, Callable, Any

class InputHandler:
    """Odpowiedzialny za odbieranie i wstępne przetwarzanie zdarzeń wejścia (klawiatura, mysz)."""

    def __init__(self) -> None:
        self.mouse_pos: Tuple[int, int] = (0, 0)
        self.left_click_down: bool = False
        self.right_click_down: bool = False

    def handle_events(self, on_quit: Callable[[], None]) -> None:
        """Przetwarza kolejkę zdarzeń Pygame."""
        self.left_click_down = False
        self.right_click_down = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                on_quit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.left_click_down = True
                elif event.button == 3:
                    self.right_click_down = True

        self.mouse_pos = pygame.mouse.get_pos()