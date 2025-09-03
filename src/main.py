"""
Main entry point for PAUK Spider Solitaire game.

This module initializes pygame, sets up logging, and runs the main game loop
coordinating all components.
"""

import pygame
import sys
import os
import logging
from typing import Optional

# Add the parent directory to Python path to allow absolute imports
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from src.game.engine import GameEngine
from src.ui.renderer import Renderer
from src.ui.events import EventHandler
from src.config.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WINDOW_TITLE, WIN_DISPLAY_TIME
)

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('pauk_game.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class PaukGame:
    """
    Main game class that coordinates all components.
    """
    
    def __init__(self) -> None:
        """Initialize the game."""
        # Initialize pygame
        pygame.init()
        
        # Create screen
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        
        # Initialize game components
        self.engine = GameEngine()
        self.renderer = Renderer(self.screen)
        self.event_handler = EventHandler()
        
        # Game state
        self.running = True
        self.clock = pygame.time.Clock()
        
        logger.info("PAUK game initialized")
    
    def handle_events(self) -> None:
        """Process all pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                logger.info("Quit event received")
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                action_type, target_pile = self.event_handler.process_mouse_button_down(
                    event, self.engine.piles, self.renderer.button_rect
                )
                
                if action_type == "button_click":
                    success = self.engine.deal_from_stock()
                    if not success:
                        logger.warning("Failed to deal from stock")
                
                elif action_type == "pile_click" and target_pile:
                    success = self.engine.handle_pile_click(target_pile, event.pos)
                    if success and self.engine.selected_cards:
                        self.event_handler.start_drag(self.engine.selected_cards, event.pos)
                
                elif action_type == "empty_click":
                    # Cancel selection if clicking empty area
                    if self.engine.selected_cards:
                        self.engine.cancel_selection()
                        self.event_handler.stop_drag()
            
            elif event.type == pygame.MOUSEMOTION:
                self.event_handler.process_mouse_motion(event, self.engine.selected_cards)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                drop_pile = self.event_handler.process_mouse_button_up(event, self.engine.piles)
                
                if self.engine.selected_cards:
                    if drop_pile and drop_pile != self.engine.selected_pile:
                        # Try to place cards on the drop pile
                        success = self.engine.place_selected_cards(drop_pile)
                        if not success:
                            # Failed to place, return cards to original pile
                            self.engine.cancel_selection()
                    else:
                        # Dropped on same pile or empty area, cancel selection
                        self.engine.cancel_selection()
            
            elif event.type == pygame.KEYDOWN:
                action = self.event_handler.process_key_down(event)
                
                if action == "cancel_selection":
                    self.engine.cancel_selection()
                    self.event_handler.stop_drag()
                elif action == "new_game":
                    self.start_new_game()
                elif action == "show_help":
                    self.show_help()
    
    def render(self) -> None:
        """Render all game elements."""
        # Clear screen
        self.renderer.clear_screen()
        
        # Draw button
        self.renderer.draw_button()
        
        # Draw game info
        self.renderer.draw_game_info(
            self.engine.get_stock_count(),
            self.engine.get_sequences_completed()
        )
        
        # Draw piles
        self.renderer.draw_piles(self.engine.piles)
        
        # Draw selected cards if dragging
        if self.event_handler.is_dragging():
            self.renderer.draw_selected_cards(self.engine.selected_cards)
        
        # Draw win message if game is won
        if self.engine.is_game_won():
            self.renderer.draw_win_message()
        
        # Update display
        self.renderer.update_display()
    
    def start_new_game(self) -> None:
        """Start a new game."""
        self.engine.new_game()
        self.event_handler.stop_drag()
        logger.info("New game started")
    
    def show_help(self) -> None:
        """Show help information (placeholder)."""
        logger.info("Help requested (not implemented)")
        # TODO: Implement help dialog
    
    def run(self) -> None:
        """Run the main game loop."""
        logger.info("Starting main game loop")
        
        # Start the first game
        self.start_new_game()
        
        try:
            while self.running:
                # Handle events
                self.handle_events()
                
                # Render
                self.render()
                
                # Check for win condition and handle end game
                if self.engine.is_game_won():
                    pygame.time.wait(WIN_DISPLAY_TIME)
                    self.start_new_game()
                
                # Cap frame rate
                self.clock.tick(60)
        
        except Exception as e:
            logger.error(f"Error in main game loop: {e}", exc_info=True)
            raise
        
        finally:
            self.cleanup()
    
    def cleanup(self) -> None:
        """Clean up resources."""
        logger.info("Cleaning up and exiting")
        pygame.quit()
        sys.exit()


def main() -> None:
    """Main entry point."""
    try:
        game = PaukGame()
        game.run()
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()