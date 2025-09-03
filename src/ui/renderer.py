"""
Renderer module for PAUK Spider Solitaire.

This module handles all graphics rendering including cards, piles,
buttons, and game UI elements.
"""

import pygame
import logging
from typing import List, Optional
from ..models.pile import Pile
from ..models.card import Card
from ..config.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GREEN, WHITE, BUTTON_COLOR,
    BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_X, BUTTON_Y, BUTTON_TEXT,
    FONT_FAMILY, FONT_SIZE_SMALL, FONT_SIZE_LARGE
)

# Set up logging
logger = logging.getLogger(__name__)


class Renderer:
    """
    Handles all graphics rendering for the game.
    """
    
    def __init__(self, screen: pygame.Surface) -> None:
        """
        Initialize the renderer.
        
        Args:
            screen: Pygame surface to render on
        """
        self.screen = screen
        
        # Initialize fonts
        self.font_small = pygame.font.SysFont(FONT_FAMILY, FONT_SIZE_SMALL)
        self.font_large = pygame.font.SysFont(FONT_FAMILY, FONT_SIZE_LARGE)
        
        # Button rectangle for collision detection
        self.button_rect = pygame.Rect(BUTTON_X, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT)
        
        logger.info("Renderer initialized")
    
    def clear_screen(self) -> None:
        """Clear the screen with background color."""
        self.screen.fill(GREEN)
    
    def draw_button(self) -> pygame.Rect:
        """
        Draw the stock button.
        
        Returns:
            Button rectangle for collision detection
        """
        # Draw button background
        pygame.draw.rect(self.screen, BUTTON_COLOR, self.button_rect, border_radius=5)
        
        # Draw button text
        text_surface = self.font_small.render(BUTTON_TEXT, True, WHITE)
        text_rect = text_surface.get_rect(center=self.button_rect.center)
        self.screen.blit(text_surface, text_rect)
        
        return self.button_rect
    
    def draw_piles(self, piles: List[Pile]) -> None:
        """
        Draw all game piles.
        
        Args:
            piles: List of piles to draw
        """
        for pile in piles:
            pile.draw(self.screen)
    
    def draw_selected_cards(self, selected_cards: Optional[List[Card]]) -> None:
        """
        Draw selected cards that are being dragged.
        
        Args:
            selected_cards: List of cards being dragged, or None
        """
        if selected_cards:
            for card in selected_cards:
                card.draw(self.screen, card.rect.x, card.rect.y)
    
    def draw_win_message(self) -> None:
        """Draw the victory message."""
        text_surface = self.font_large.render("VICTORY!", True, WHITE)
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        
        # Draw semi-transparent background
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        # Draw victory text
        self.screen.blit(text_surface, text_rect)
    
    def draw_game_info(self, stock_count: int, sequences_completed: int) -> None:
        """
        Draw game information like stock count and sequences completed.
        
        Args:
            stock_count: Number of cards remaining in stock
            sequences_completed: Number of complete sequences removed
        """
        # Stock count
        stock_text = f"Stock: {stock_count}"
        stock_surface = self.font_small.render(stock_text, True, WHITE)
        self.screen.blit(stock_surface, (10, 10))
        
        # Sequences completed
        sequences_text = f"Sequences: {sequences_completed}"
        sequences_surface = self.font_small.render(sequences_text, True, WHITE)
        self.screen.blit(sequences_surface, (10, 35))
    
    def draw_pile_outline(self, pile: Pile, color: tuple = WHITE, width: int = 2) -> None:
        """
        Draw an outline around a pile (useful for highlighting).
        
        Args:
            pile: Pile to outline
            color: Outline color
            width: Outline width
        """
        pygame.draw.rect(self.screen, color, pile.rect, width=width)
    
    def update_display(self) -> None:
        """Update the display."""
        pygame.display.flip()
    
    def is_button_clicked(self, mouse_pos: tuple) -> bool:
        """
        Check if the button was clicked.
        
        Args:
            mouse_pos: Mouse position
            
        Returns:
            True if button was clicked, False otherwise
        """
        return self.button_rect.collidepoint(mouse_pos)