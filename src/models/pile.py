"""
Pile model for PAUK Spider Solitaire game.

This module contains the Pile class which manages collections of cards
in game piles with proper positioning and collision detection.
"""

import pygame
from typing import List, Optional
from .card import Card
from ..config.constants import CARD_WIDTH, CARD_HEIGHT, CARD_GAP


class Pile:
    """
    Represents a pile of cards in the Spider Solitaire game.
    
    Attributes:
        cards (List[Card]): List of cards in the pile (bottom to top)
        x (int): X coordinate of the pile
        y (int): Y coordinate of the pile
        rect (pygame.Rect): Rectangle for collision detection
    """
    
    def __init__(self, x: int, y: int) -> None:
        """
        Initialize a new pile.
        
        Args:
            x: X coordinate of the pile
            y: Y coordinate of the pile
        """
        self.cards: List[Card] = []
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x, y, CARD_WIDTH, CARD_HEIGHT)
    
    def __len__(self) -> int:
        """Return the number of cards in the pile."""
        return len(self.cards)
    
    def __bool__(self) -> bool:
        """Return True if pile has cards, False if empty."""
        return bool(self.cards)
    
    def is_empty(self) -> bool:
        """Check if the pile is empty."""
        return len(self.cards) == 0
    
    def top_card(self) -> Optional[Card]:
        """Get the top card without removing it."""
        return self.cards[-1] if self.cards else None
    
    def add_card(self, card: Card) -> None:
        """
        Add a card to the top of the pile.
        
        Args:
            card: Card to add to the pile
        """
        self.cards.append(card)
        self._update_layout()
    
    def add_cards(self, cards: List[Card]) -> None:
        """
        Add multiple cards to the pile.
        
        Args:
            cards: List of cards to add (in order)
        """
        self.cards.extend(cards)
        self._update_layout()
    
    def remove_card(self) -> Optional[Card]:
        """
        Remove and return the top card.
        
        Returns:
            The removed card, or None if pile is empty
        """
        if self.cards:
            card = self.cards.pop()
            self._update_layout()
            return card
        return None
    
    def remove_cards_from(self, index: int) -> List[Card]:
        """
        Remove and return cards from the specified index to the top.
        
        Args:
            index: Starting index (inclusive)
            
        Returns:
            List of removed cards
        """
        if index < 0 or index >= len(self.cards):
            return []
        
        removed_cards = self.cards[index:]
        self.cards = self.cards[:index]
        self._update_layout()
        return removed_cards
    
    def peek_cards_from(self, index: int) -> List[Card]:
        """
        Get cards from the specified index to the top without removing them.
        
        Args:
            index: Starting index (inclusive)
            
        Returns:
            List of cards from index to top
        """
        if index < 0 or index >= len(self.cards):
            return []
        return self.cards[index:]
    
    def flip_top_card(self) -> bool:
        """
        Flip the top card face-up if it exists and is face-down.
        
        Returns:
            True if a card was flipped, False otherwise
        """
        top = self.top_card()
        if top and not top.face_up:
            top.flip()
            return True
        return False
    
    def _update_layout(self) -> None:
        """Update the position of all cards and pile rectangle."""
        # Update pile rectangle height based on number of cards
        if self.cards:
            self.rect.height = CARD_HEIGHT + (len(self.cards) - 1) * CARD_GAP
        else:
            self.rect.height = CARD_HEIGHT
        
        # Update card positions
        for i, card in enumerate(self.cards):
            card.set_position(self.x, self.y + i * CARD_GAP)
    
    def get_card_at_position(self, pos: tuple) -> Optional[int]:
        """
        Get the index of the card at the given mouse position.
        
        Args:
            pos: Mouse position (x, y)
            
        Returns:
            Index of the clicked card, or None if no card was clicked
        """
        # Check cards from top to bottom
        for i in range(len(self.cards) - 1, -1, -1):
            card = self.cards[i]
            
            # Define clickable area
            if i == len(self.cards) - 1:
                # Top card is fully clickable
                clickable_rect = card.rect
            else:
                # Lower cards only have a strip clickable
                clickable_rect = pygame.Rect(card.rect.x, card.rect.y, CARD_WIDTH, CARD_GAP)
            
            if clickable_rect.collidepoint(pos):
                return i
        
        return None
    
    def draw(self, screen: pygame.Surface) -> None:
        """
        Draw all cards in the pile.
        
        Args:
            screen: Pygame surface to draw on
        """
        for card in self.cards:
            card.draw(screen, card.rect.x, card.rect.y)