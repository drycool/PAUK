"""
Event handler module for PAUK Spider Solitaire.

This module processes all user input events including mouse clicks,
movement, and keyboard input.
"""

import pygame
import logging
from typing import List, Optional, Tuple
from ..models.card import Card
from ..models.pile import Pile
from ..config.constants import CARD_GAP, SCREEN_WIDTH, SCREEN_HEIGHT, CARD_WIDTH, CARD_HEIGHT

# Set up logging
logger = logging.getLogger(__name__)


class EventHandler:
    """
    Handles all user input events for the game.
    """
    
    def __init__(self) -> None:
        """Initialize the event handler."""
        self.dragging = False
        self.drag_offset_x = 0
        self.drag_offset_y = 0
        
        logger.info("Event handler initialized")
    
    def start_drag(self, selected_cards: List[Card], mouse_pos: Tuple[int, int]) -> None:
        """
        Start dragging selected cards.
        
        Args:
            selected_cards: Cards being dragged
            mouse_pos: Current mouse position
        """
        if not selected_cards:
            return
        
        self.dragging = True
        first_card = selected_cards[0]
        self.drag_offset_x = first_card.rect.x - mouse_pos[0]
        self.drag_offset_y = first_card.rect.y - mouse_pos[1]
        
        logger.debug(f"Started dragging {len(selected_cards)} cards")
    
    def update_drag(self, selected_cards: Optional[List[Card]], mouse_pos: Tuple[int, int]) -> None:
        """
        Update card positions during drag.
        
        Args:
            selected_cards: Cards being dragged
            mouse_pos: Current mouse position
        """
        if not self.dragging or not selected_cards:
            return
        
        # Calculate new position with bounds checking
        new_x = max(0, min(mouse_pos[0] + self.drag_offset_x, SCREEN_WIDTH - CARD_WIDTH))
        new_y = max(0, min(mouse_pos[1] + self.drag_offset_y, SCREEN_HEIGHT - CARD_HEIGHT))
        
        # Update positions of all selected cards
        for i, card in enumerate(selected_cards):
            card.rect.x = new_x
            card.rect.y = new_y + i * CARD_GAP
    
    def stop_drag(self) -> None:
        """Stop dragging cards."""
        self.dragging = False
        self.drag_offset_x = 0
        self.drag_offset_y = 0
        
        logger.debug("Stopped dragging")
    
    def find_pile_at_position(self, piles: List[Pile], mouse_pos: Tuple[int, int]) -> Optional[Pile]:
        """
        Find which pile is at the given mouse position.
        
        Args:
            piles: List of all game piles
            mouse_pos: Mouse position to check
            
        Returns:
            Pile at the position, or None if no pile found
        """
        for pile in piles:
            if pile.rect.collidepoint(mouse_pos):
                return pile
        return None
    
    def process_mouse_button_down(self, event: pygame.event.Event, 
                                piles: List[Pile],
                                button_rect: pygame.Rect) -> Tuple[str, Optional[Pile]]:
        """
        Process mouse button down event.
        
        Args:
            event: Pygame mouse button down event
            piles: List of all game piles
            button_rect: Stock button rectangle
            
        Returns:
            Tuple of (action_type, target_pile) where action_type is:
            - "button_click": Stock button was clicked
            - "pile_click": A pile was clicked
            - "empty_click": Empty area was clicked
        """
        mouse_pos = event.pos
        
        # Check if button was clicked
        if button_rect.collidepoint(mouse_pos):
            logger.debug("Stock button clicked")
            return ("button_click", None)
        
        # Check if a pile was clicked
        clicked_pile = self.find_pile_at_position(piles, mouse_pos)
        if clicked_pile:
            logger.debug(f"Pile clicked at position {mouse_pos}")
            return ("pile_click", clicked_pile)
        
        # Empty area clicked
        logger.debug("Empty area clicked")
        return ("empty_click", None)
    
    def process_mouse_motion(self, event: pygame.event.Event,
                           selected_cards: Optional[List[Card]]) -> None:
        """
        Process mouse motion event.
        
        Args:
            event: Pygame mouse motion event
            selected_cards: Currently selected cards
        """
        if self.dragging:
            self.update_drag(selected_cards, event.pos)
    
    def process_mouse_button_up(self, event: pygame.event.Event,
                              piles: List[Pile]) -> Optional[Pile]:
        """
        Process mouse button up event.
        
        Args:
            event: Pygame mouse button up event
            piles: List of all game piles
            
        Returns:
            Pile where cards should be dropped, or None
        """
        if not self.dragging:
            return None
        
        # Find pile under mouse cursor
        drop_pile = self.find_pile_at_position(piles, event.pos)
        
        # Stop dragging
        self.stop_drag()
        
        if drop_pile:
            logger.debug(f"Cards dropped on pile at {event.pos}")
        else:
            logger.debug("Cards dropped on empty area")
        
        return drop_pile
    
    def process_key_down(self, event: pygame.event.Event) -> Optional[str]:
        """
        Process keyboard key down event.
        
        Args:
            event: Pygame key down event
            
        Returns:
            Action string for recognized keys, None otherwise
        """
        if event.key == pygame.K_ESCAPE:
            logger.debug("Escape key pressed")
            return "cancel_selection"
        elif event.key == pygame.K_F2:
            logger.debug("F2 key pressed")
            return "new_game"
        elif event.key == pygame.K_F1:
            logger.debug("F1 key pressed")
            return "show_help"
        
        return None
    
    def is_dragging(self) -> bool:
        """Check if currently dragging cards."""
        return self.dragging