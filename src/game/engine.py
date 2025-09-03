"""
Main game engine for PAUK Spider Solitaire.

This module contains the GameEngine class which manages the overall game state,
deck creation, card dealing, and game flow coordination.
"""

import random
import logging
from typing import List, Optional, Tuple
from ..models.card import Card
from ..models.pile import Pile
from ..game.rules import (
    can_place_card_on_pile, can_select_cards_from_pile,
    remove_complete_sequence_from_pile, check_win_condition,
    auto_flip_cards
)
from ..config.constants import (
    SUITS, RANKS, DECKS_COUNT, PILE_COUNT,
    PILE_START_X, PILE_START_Y, CARD_WIDTH, PILE_SPACING,
    INITIAL_CARDS_PER_PILE
)

# Set up logging
logger = logging.getLogger(__name__)


class GameEngine:
    """
    Main game engine for Spider Solitaire.
    
    Manages game state, deck, piles, and game flow.
    """
    
    def __init__(self) -> None:
        """Initialize the game engine."""
        self.piles: List[Pile] = []
        self.stock: List[Card] = []
        self.selected_cards: Optional[List[Card]] = None
        self.selected_pile: Optional[Pile] = None
        self.selected_index: int = -1
        self.game_won = False
        self.sequences_completed = 0
        
        logger.info("Game engine initialized")
    
    def create_deck(self) -> List[Card]:
        """
        Create and shuffle a deck of cards.
        
        Returns:
            Shuffled list of Card objects
        """
        deck = []
        
        # Create specified number of standard decks
        for _ in range(DECKS_COUNT):
            for suit in SUITS:
                for rank in RANKS:
                    deck.append(Card(suit, rank))
        
        random.shuffle(deck)
        logger.info(f"Created and shuffled deck with {len(deck)} cards")
        return deck
    
    def setup_piles(self) -> None:
        """Create the game piles with proper positioning."""
        self.piles = []
        
        for i in range(PILE_COUNT):
            x = PILE_START_X + i * (CARD_WIDTH + PILE_SPACING)
            pile = Pile(x, PILE_START_Y)
            self.piles.append(pile)
        
        logger.info(f"Created {PILE_COUNT} game piles")
    
    def deal_initial_cards(self) -> None:
        """Deal the initial cards to the piles."""
        deck = self.create_deck()
        
        # Deal cards according to initial distribution
        for pile_index, card_count in enumerate(INITIAL_CARDS_PER_PILE):
            pile = self.piles[pile_index]
            
            for _ in range(card_count):
                if deck:
                    card = deck.pop()
                    pile.add_card(card)
        
        # Flip the top card of each pile face-up
        for pile in self.piles:
            pile.flip_top_card()
        
        # Remaining cards go to stock
        self.stock = deck
        logger.info(f"Dealt initial cards, {len(self.stock)} cards in stock")
    
    def new_game(self) -> None:
        """Start a new game."""
        self.setup_piles()
        self.deal_initial_cards()
        self.selected_cards = None
        self.selected_pile = None
        self.selected_index = -1
        self.game_won = False
        self.sequences_completed = 0
        
        logger.info("New game started")
    
    def deal_from_stock(self) -> bool:
        """
        Deal one card to each pile from the stock.
        
        Returns:
            True if cards were dealt, False if stock is empty
        """
        if not self.stock:
            logger.warning("Cannot deal from stock: stock is empty")
            return False
        
        if len(self.stock) < PILE_COUNT:
            logger.warning(f"Not enough cards in stock: {len(self.stock)} < {PILE_COUNT}")
            return False
        
        # Deal one card to each pile
        for pile in self.piles:
            if self.stock:
                card = self.stock.pop()
                card.face_up = True
                pile.add_card(card)
        
        logger.info(f"Dealt from stock, {len(self.stock)} cards remaining")
        return True
    
    def select_cards(self, pile: Pile, start_index: int) -> bool:
        """
        Select cards from a pile starting at the given index.
        
        Args:
            pile: Source pile
            start_index: Index to start selection from
            
        Returns:
            True if cards were selected, False otherwise
        """
        if not can_select_cards_from_pile(pile, start_index):
            logger.debug("Cannot select cards: invalid selection")
            return False
        
        # Store selection
        self.selected_cards = pile.remove_cards_from(start_index)
        self.selected_pile = pile
        self.selected_index = start_index
        
        logger.debug(f"Selected {len(self.selected_cards)} cards from pile")
        return True
    
    def place_selected_cards(self, target_pile: Pile) -> bool:
        """
        Place selected cards on the target pile.
        
        Args:
            target_pile: Pile to place cards on
            
        Returns:
            True if cards were placed, False otherwise
        """
        if not self.selected_cards:
            logger.debug("No cards selected")
            return False
        
        # Check if first selected card can be placed
        first_card = self.selected_cards[0]
        if not can_place_card_on_pile(first_card, target_pile):
            logger.debug("Cannot place selected cards on target pile")
            return False
        
        # Place all selected cards
        target_pile.add_cards(self.selected_cards)
        
        # Check for complete sequence and remove if found
        if remove_complete_sequence_from_pile(target_pile):
            self.sequences_completed += 1
            logger.info(f"Complete sequence removed! Total: {self.sequences_completed}")
        
        # Clear selection
        self.selected_cards = None
        self.selected_pile = None
        self.selected_index = -1
        
        # Check win condition
        self.game_won = check_win_condition(self.piles)
        
        return True
    
    def cancel_selection(self) -> bool:
        """
        Cancel current selection and return cards to original pile.
        
        Returns:
            True if selection was cancelled, False if no selection
        """
        if not self.selected_cards or not self.selected_pile:
            return False
        
        # Return cards to original pile
        self.selected_pile.add_cards(self.selected_cards)
        
        # Clear selection
        self.selected_cards = None
        self.selected_pile = None
        self.selected_index = -1
        
        logger.debug("Selection cancelled, cards returned to original pile")
        return True
    
    def handle_pile_click(self, pile: Pile, mouse_pos: Tuple[int, int]) -> bool:
        """
        Handle a click on a pile.
        
        Args:
            pile: Clicked pile
            mouse_pos: Mouse position
            
        Returns:
            True if action was taken, False otherwise
        """
        # If we have selected cards, try to place them
        if self.selected_cards:
            if pile != self.selected_pile:
                return self.place_selected_cards(pile)
            else:
                # Clicked on same pile, cancel selection
                return self.cancel_selection()
        
        # No selection, try to select cards from this pile
        card_index = pile.get_card_at_position(mouse_pos)
        if card_index is not None:
            return self.select_cards(pile, card_index)
        
        return False
    
    def get_stock_count(self) -> int:
        """Get the number of cards remaining in stock."""
        return len(self.stock)
    
    def is_game_won(self) -> bool:
        """Check if the game has been won."""
        return self.game_won
    
    def get_sequences_completed(self) -> int:
        """Get the number of complete sequences removed."""
        return self.sequences_completed