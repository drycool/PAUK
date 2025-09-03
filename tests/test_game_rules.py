"""
Unit tests for the game rules module.

Tests the rule validation functions including card placement rules,
sequence validation, and complete sequence detection.
"""

import unittest
import pygame
from src.models.card import Card
from src.models.pile import Pile
from src.game.rules import (
    get_rank_index, can_place_card_on_pile, can_select_cards_from_pile,
    is_complete_sequence, check_pile_for_complete_sequence,
    check_win_condition
)


class TestGameRules(unittest.TestCase):
    """Test cases for game rules."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Initialize pygame for testing
        pygame.init()
    
    def tearDown(self):
        """Clean up after each test method."""
        pygame.quit()
    
    def test_get_rank_index(self):
        """Test rank index calculation."""
        self.assertEqual(get_rank_index('A'), 0)
        self.assertEqual(get_rank_index('2'), 1)
        self.assertEqual(get_rank_index('K'), 12)
        self.assertEqual(get_rank_index('invalid'), -1)
    
    def test_can_place_card_on_empty_pile(self):
        """Test that any card can be placed on empty pile."""
        pile = Pile(100, 100)
        card = Card('♠', 'K')
        
        self.assertTrue(can_place_card_on_pile(card, pile))
    
    def test_can_place_card_valid_sequence(self):
        """Test placing card in valid descending sequence."""
        pile = Pile(100, 100)
        king = Card('♠', 'K')
        queen = Card('♠', 'Q')
        
        king.face_up = True
        pile.add_card(king)
        
        self.assertTrue(can_place_card_on_pile(queen, pile))
    
    def test_cannot_place_card_different_suit(self):
        """Test that cards of different suits cannot be placed."""
        pile = Pile(100, 100)
        king = Card('♠', 'K')
        queen = Card('♥', 'Q')  # Different suit
        
        king.face_up = True
        pile.add_card(king)
        
        self.assertFalse(can_place_card_on_pile(queen, pile))
    
    def test_cannot_place_card_wrong_rank(self):
        """Test that wrong rank cannot be placed."""
        pile = Pile(100, 100)
        king = Card('♠', 'K')
        jack = Card('♠', 'J')  # Skips Queen
        
        king.face_up = True
        pile.add_card(king)
        
        self.assertFalse(can_place_card_on_pile(jack, pile))
    
    def test_can_select_face_up_single_card(self):
        """Test selecting single face-up card."""
        pile = Pile(100, 100)
        card = Card('♠', 'K')
        card.face_up = True
        pile.add_card(card)
        
        self.assertTrue(can_select_cards_from_pile(pile, 0))
    
    def test_cannot_select_face_down_card(self):
        """Test cannot select face-down card."""
        pile = Pile(100, 100)
        card = Card('♠', 'K')
        card.face_up = False  # Face down
        pile.add_card(card)
        
        self.assertFalse(can_select_cards_from_pile(pile, 0))
    
    def test_can_select_valid_sequence(self):
        """Test selecting valid descending sequence."""
        pile = Pile(100, 100)
        
        # Create valid sequence: K, Q, J of spades
        king = Card('♠', 'K')
        queen = Card('♠', 'Q')
        jack = Card('♠', 'J')
        
        king.face_up = True
        queen.face_up = True
        jack.face_up = True
        
        pile.add_card(king)
        pile.add_card(queen)
        pile.add_card(jack)
        
        # Should be able to select from any valid position
        self.assertTrue(can_select_cards_from_pile(pile, 0))  # All three
        self.assertTrue(can_select_cards_from_pile(pile, 1))  # Queen and Jack
        self.assertTrue(can_select_cards_from_pile(pile, 2))  # Just Jack
    
    def test_cannot_select_invalid_sequence(self):
        """Test cannot select invalid sequence."""
        pile = Pile(100, 100)
        
        # Create invalid sequence: K of spades, Q of hearts
        king = Card('♠', 'K')
        queen = Card('♥', 'Q')  # Different suit
        
        king.face_up = True
        queen.face_up = True
        
        pile.add_card(king)
        pile.add_card(queen)
        
        # Should not be able to select from start
        self.assertFalse(can_select_cards_from_pile(pile, 0))
        # But can select just the queen
        self.assertTrue(can_select_cards_from_pile(pile, 1))
    
    def test_is_complete_sequence_valid(self):
        """Test detection of valid complete sequence."""
        # Create complete K-A sequence
        ranks = ['K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2', 'A']
        cards = [Card('♠', rank) for rank in ranks]
        
        self.assertTrue(is_complete_sequence(cards))
    
    def test_is_complete_sequence_wrong_length(self):
        """Test rejection of wrong length sequence."""
        # Only 12 cards instead of 13
        ranks = ['K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2']
        cards = [Card('♠', rank) for rank in ranks]
        
        self.assertFalse(is_complete_sequence(cards))
    
    def test_is_complete_sequence_mixed_suits(self):
        """Test rejection of mixed suits."""
        ranks = ['K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2', 'A']
        cards = []
        for i, rank in enumerate(ranks):
            suit = '♠' if i % 2 == 0 else '♥'  # Alternate suits
            cards.append(Card(suit, rank))
        
        self.assertFalse(is_complete_sequence(cards))
    
    def test_is_complete_sequence_wrong_order(self):
        """Test rejection of wrong rank order."""
        # Wrong order: A to K instead of K to A
        ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        cards = [Card('♠', rank) for rank in ranks]
        
        self.assertFalse(is_complete_sequence(cards))
    
    def test_check_pile_for_complete_sequence(self):
        """Test checking pile for complete sequence."""
        pile = Pile(100, 100)
        
        # Add some random cards first
        pile.add_card(Card('♥', '5'))
        pile.add_card(Card('♦', '8'))
        
        # Add complete sequence on top
        ranks = ['K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2', 'A']
        for rank in ranks:
            pile.add_card(Card('♠', rank))
        
        self.assertTrue(check_pile_for_complete_sequence(pile))
    
    def test_check_win_condition_all_empty(self):
        """Test win condition when all piles are empty."""
        piles = [Pile(i * 100, 100) for i in range(10)]
        
        # All piles are empty
        self.assertTrue(check_win_condition(piles))
    
    def test_check_win_condition_some_cards_remain(self):
        """Test win condition when cards remain."""
        piles = [Pile(i * 100, 100) for i in range(10)]
        
        # Add a card to one pile
        piles[0].add_card(Card('♠', 'K'))
        
        self.assertFalse(check_win_condition(piles))


if __name__ == '__main__':
    unittest.main()