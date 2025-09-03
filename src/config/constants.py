"""
Game constants and configuration values for PAUK Spider Solitaire.
All magic numbers and configuration values are centralized here.
"""

# Window configuration
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
WINDOW_TITLE = "PAUK - Spider Solitaire"

# Colors (RGB tuples)
GREEN = (53, 101, 77)  # Background color
WHITE = (255, 255, 255)  # Card background and text
BLACK = (0, 0, 0)  # Black suit color
RED = (255, 0, 0)  # Red suit color
CARD_BACK_COLOR = (0, 50, 0)  # Face-down card color
BUTTON_COLOR = (70, 130, 180)  # Button background color

# Card configuration
CARD_WIDTH = 70
CARD_HEIGHT = 100
CARD_GAP = 20  # Vertical offset between cards in piles
CARD_BORDER_RADIUS = 5

# Game layout
PILE_START_X = 50  # First pile X position
PILE_START_Y = 150  # All piles Y position
PILE_COUNT = 10  # Number of game piles
PILE_SPACING = 10  # Horizontal gap between piles

# Button configuration
BUTTON_WIDTH = 120
BUTTON_HEIGHT = 40
BUTTON_X = SCREEN_WIDTH - 150
BUTTON_Y = 50
BUTTON_TEXT = "Add Cards"

# Font configuration
FONT_FAMILY = 'Arial'
FONT_SIZE_SMALL = 18
FONT_SIZE_LARGE = 32

# Game rules
SUITS = ['♥', '♦', '♣', '♠']
RANKS = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
RANKS_ORDER = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']  # For compatibility
RED_SUITS = ['♥', '♦']
BLACK_SUITS = ['♣', '♠']
DECKS_COUNT = 2  # Number of standard decks to use
COMPLETE_SEQUENCE_LENGTH = 13  # K to A

# Initial deal configuration
INITIAL_CARDS_PER_PILE = [6, 6, 6, 6, 5, 5, 5, 5, 5, 5]  # Cards in each pile at start

# Game timing
WIN_DISPLAY_TIME = 3000  # Milliseconds to show win message