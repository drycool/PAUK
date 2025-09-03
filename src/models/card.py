"""
Card model for PAUK Spider Solitaire game.

This module contains the Card class which represents individual playing cards
with suit, rank, visibility state, and rendering capabilities.
"""

import pygame
from typing import Tuple
from ..config.constants import (
    CARD_WIDTH, CARD_HEIGHT, WHITE, RED, BLACK, CARD_BACK_COLOR,
    RED_SUITS, CARD_BORDER_RADIUS
)


class Card:
    """
    Represents a playing card in the Spider Solitaire game.
    
    Attributes:
        suit (str): Card suit (♥, ♦, ♣, ♠)
        rank (str): Card rank (A, 2-10, J, Q, K)
        face_up (bool): Whether card is face-up (visible)
        rect (pygame.Rect): Rectangle for position and collision detection
    """
    
    def __init__(self, suit: str, rank: str) -> None:
        """
        Initialize a new card.
        
        Args:
            suit: Card suit (♥, ♦, ♣, ♠)
            rank: Card rank (A, 2-10, J, Q, K)
        """
        self.suit = suit
        self.rank = rank
        self.face_up = False
        self.rect = pygame.Rect(0, 0, CARD_WIDTH, CARD_HEIGHT)
    
    def __str__(self) -> str:
        """Return string representation of the card."""
        return f"{self.rank}{self.suit}"
    
    def __repr__(self) -> str:
        """Return detailed string representation for debugging."""
        return f"Card({self.suit!r}, {self.rank!r}, face_up={self.face_up})"
    
    def is_red(self) -> bool:
        """Check if card is red (hearts or diamonds)."""
        return self.suit in RED_SUITS
    
    def is_black(self) -> bool:
        """Check if card is black (clubs or spades)."""
        return not self.is_red()
    
    def get_color(self) -> Tuple[int, int, int]:
        """Get the display color for this card."""
        return RED if self.is_red() else BLACK
    
    def draw(self, screen: pygame.Surface, x: int, y: int) -> None:
        """
        Draw the card at the specified position.
        
        Args:
            screen: Pygame surface to draw on
            x: X coordinate
            y: Y coordinate
        """
        self.rect.topleft = (x, y)
        
        if self.face_up:
            # Draw face-up card with white background and colored suit
            pygame.draw.rect(screen, WHITE, self.rect, border_radius=CARD_BORDER_RADIUS)
            
            # Create font for card text
            font = pygame.font.SysFont('Arial', 18)
            text = font.render(f"{self.rank}{self.suit}", True, self.get_color())
            screen.blit(text, (x + 5, y + 5))
        else:
            # Draw face-down card with green background
            pygame.draw.rect(screen, CARD_BACK_COLOR, self.rect, border_radius=CARD_BORDER_RADIUS)
    
    def flip(self) -> None:
        """Flip the card (toggle face_up state)."""
        self.face_up = not self.face_up
    
    def set_position(self, x: int, y: int) -> None:
        """Set the card's position."""
        self.rect.topleft = (x, y)