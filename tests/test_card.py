"""
Unit tests for the Card model.

Tests the Card class functionality including initialization,
state management, and display properties.
"""

import unittest
import pygame
from src.models.card import Card


class TestCard(unittest.TestCase):
    """Test cases for the Card class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Initialize pygame for testing (required for Rect objects)
        pygame.init()
        
        self.card = Card('♠', 'A')
    
    def tearDown(self):
        """Clean up after each test method."""
        pygame.quit()
    
    def test_card_initialization(self):
        """Test card is properly initialized."""
        self.assertEqual(self.card.suit, '♠')
        self.assertEqual(self.card.rank, 'A')
        self.assertFalse(self.card.face_up)
        self.assertIsNotNone(self.card.rect)
    
    def test_string_representation(self):
        """Test string representation of card."""
        self.assertEqual(str(self.card), 'A♠')
    
    def test_repr_representation(self):
        """Test repr representation of card."""
        expected = "Card('♠', 'A', face_up=False)"
        self.assertEqual(repr(self.card), expected)
    
    def test_color_detection_red_hearts(self):
        """Test red color detection for hearts."""
        heart_card = Card('♥', 'K')
        self.assertTrue(heart_card.is_red())
        self.assertFalse(heart_card.is_black())
    
    def test_color_detection_red_diamonds(self):
        """Test red color detection for diamonds."""
        diamond_card = Card('♦', 'Q')
        self.assertTrue(diamond_card.is_red())
        self.assertFalse(diamond_card.is_black())
    
    def test_color_detection_black_clubs(self):
        """Test black color detection for clubs."""
        club_card = Card('♣', 'J')
        self.assertFalse(club_card.is_red())
        self.assertTrue(club_card.is_black())
    
    def test_color_detection_black_spades(self):
        """Test black color detection for spades."""
        spade_card = Card('♠', '10')
        self.assertFalse(spade_card.is_red())
        self.assertTrue(spade_card.is_black())
    
    def test_flip_card(self):
        """Test card flipping functionality."""
        # Card starts face down
        self.assertFalse(self.card.face_up)
        
        # Flip to face up
        self.card.flip()
        self.assertTrue(self.card.face_up)
        
        # Flip back to face down
        self.card.flip()
        self.assertFalse(self.card.face_up)
    
    def test_set_position(self):
        """Test setting card position."""
        self.card.set_position(100, 200)
        self.assertEqual(self.card.rect.x, 100)
        self.assertEqual(self.card.rect.y, 200)
    
    def test_get_color_red_card(self):
        """Test get_color returns correct RGB for red cards."""
        red_card = Card('♥', '2')
        color = red_card.get_color()
        self.assertEqual(color, (255, 0, 0))  # RED constant
    
    def test_get_color_black_card(self):
        """Test get_color returns correct RGB for black cards."""
        black_card = Card('♠', '3')
        color = black_card.get_color()
        self.assertEqual(color, (0, 0, 0))  # BLACK constant


if __name__ == '__main__':
    unittest.main()