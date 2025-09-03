"""
Game rules and validation logic for PAUK Spider Solitaire.

This module contains all the rule validation functions for the Spider Solitaire game,
including card placement rules, sequence validation, and win conditions.
"""

import logging
from typing import List
from ..models.card import Card
from ..models.pile import Pile
from ..config.constants import RANKS_ORDER, COMPLETE_SEQUENCE_LENGTH

# Set up logging
logger = logging.getLogger(__name__)


def get_rank_index(rank: str) -> int:
    """
    Get the numerical index of a card rank for comparison.
    
    Args:
        rank: Card rank (A, 2-10, J, Q, K)
        
    Returns:
        Index of the rank (0 for A, 12 for K)
    """
    try:
        return RANKS_ORDER.index(rank)
    except ValueError:
        logger.error(f"Invalid rank: {rank}")
        return -1


def can_place_card_on_pile(card: Card, pile: Pile) -> bool:
    """
    Check if a card can be placed on top of a pile.
    
    Rules:
    - Any card can be placed on an empty pile
    - Cards must be placed in descending order of same suit
    
    Args:
        card: Card to place
        pile: Target pile
        
    Returns:
        True if the card can be placed, False otherwise
    """
    if pile.is_empty():
        return True
    
    top_card = pile.top_card()
    if not top_card:
        return True
    
    # Cards must be same suit and descending order
    if card.suit != top_card.suit:
        logger.debug(f"Cannot place {card} on {top_card}: different suits")
        return False
    
    top_rank_index = get_rank_index(top_card.rank)
    card_rank_index = get_rank_index(card.rank)
    
    # Card must be one rank lower (descending order)
    can_place = top_rank_index == card_rank_index + 1
    
    if not can_place:
        logger.debug(f"Cannot place {card} on {top_card}: wrong rank order")
    
    return can_place


def can_select_cards_from_pile(pile: Pile, start_index: int) -> bool:
    """
    Check if cards can be selected from a pile starting at the given index.
    
    Rules:
    - All cards must be face-up
    - Cards must form a valid descending sequence of same suit
    
    Args:
        pile: Source pile
        start_index: Index to start selection from
        
    Returns:
        True if the cards can be selected, False otherwise
    """
    if start_index < 0 or start_index >= len(pile.cards):
        logger.debug(f"Invalid start index: {start_index}")
        return False
    
    cards_to_check = pile.cards[start_index:]
    
    # All cards must be face-up
    for i, card in enumerate(cards_to_check):
        if not card.face_up:
            logger.debug(f"Card at index {start_index + i} is face down")
            return False
    
    # Check sequence validity (same suit, descending order)
    for i in range(1, len(cards_to_check)):
        prev_card = cards_to_check[i - 1]
        curr_card = cards_to_check[i]
        
        if prev_card.suit != curr_card.suit:
            logger.debug(f"Sequence broken: different suits {prev_card} -> {curr_card}")
            return False
        
        prev_rank_index = get_rank_index(prev_card.rank)
        curr_rank_index = get_rank_index(curr_card.rank)
        
        if prev_rank_index != curr_rank_index + 1:
            logger.debug(f"Sequence broken: wrong order {prev_card} -> {curr_card}")
            return False
    
    return True


def is_complete_sequence(cards: List[Card]) -> bool:
    """
    Check if a list of cards forms a complete K-A sequence of same suit.
    
    Args:
        cards: List of cards to check (should be in order from King to Ace)
        
    Returns:
        True if it's a complete sequence, False otherwise
    """
    if len(cards) != COMPLETE_SEQUENCE_LENGTH:
        return False
    
    # All cards must be same suit
    if len(set(card.suit for card in cards)) != 1:
        logger.debug("Complete sequence check failed: multiple suits")
        return False
    
    # Check if ranks form K to A sequence
    expected_ranks = ['K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2', 'A']
    actual_ranks = [card.rank for card in cards]
    
    is_complete = actual_ranks == expected_ranks
    
    if not is_complete:
        logger.debug(f"Complete sequence check failed: {actual_ranks} != {expected_ranks}")
    
    return is_complete


def check_pile_for_complete_sequence(pile: Pile) -> bool:
    """
    Check if the top 13 cards of a pile form a complete sequence.
    
    Args:
        pile: Pile to check
        
    Returns:
        True if top 13 cards form a complete sequence, False otherwise
    """
    if len(pile.cards) < COMPLETE_SEQUENCE_LENGTH:
        return False
    
    # Get the top 13 cards
    top_cards = pile.cards[-COMPLETE_SEQUENCE_LENGTH:]
    return is_complete_sequence(top_cards)


def remove_complete_sequence_from_pile(pile: Pile) -> bool:
    """
    Remove a complete sequence from the top of a pile if it exists.
    
    Args:
        pile: Pile to check and modify
        
    Returns:
        True if a sequence was removed, False otherwise
    """
    if check_pile_for_complete_sequence(pile):
        # Remove the top 13 cards
        pile.cards = pile.cards[:-COMPLETE_SEQUENCE_LENGTH]
        pile._update_layout()
        
        # Flip the new top card if it exists and is face down
        pile.flip_top_card()
        
        logger.info(f"Complete sequence removed from pile")
        return True
    
    return False


def check_win_condition(piles: List[Pile]) -> bool:
    """
    Check if the game has been won (all piles are empty).
    
    Args:
        piles: List of all game piles
        
    Returns:
        True if all piles are empty, False otherwise
    """
    all_empty = all(pile.is_empty() for pile in piles)
    
    if all_empty:
        logger.info("Game won - all piles are empty!")
    
    return all_empty


def auto_flip_cards(piles: List[Pile]) -> int:
    """
    Automatically flip face-down top cards in all piles.
    
    Args:
        piles: List of all game piles
        
    Returns:
        Number of cards that were flipped
    """
    flipped_count = 0
    
    for pile in piles:
        if pile.flip_top_card():
            flipped_count += 1
    
    if flipped_count > 0:
        logger.debug(f"Auto-flipped {flipped_count} cards")
    
    return flipped_count