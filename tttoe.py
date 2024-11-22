import copy
import sys
import pygame
import random
import numpy as np
import time

# --- PIXELS ---

WIDTH = 600
HEIGHT = 600

ROWS = 3
COLS = 3
SQSIZE = WIDTH // COLS

LINE_WIDTH = 15
CIRC_WIDTH = 15
CROSS_WIDTH = 20

RADIUS = SQSIZE // 4

OFFSET = 50


# --- COLORS ---
BG_COLOR = (31, 30, 43)
LINE_COLOR = (203, 146, 144)
CIRC_COLOR = (163, 182, 190)
CROSS_COLOR = (187, 61, 56)
MHT_COLOR = (73, 142, 221)
YJ_COLOR = (117, 12, 229)


# --- PYGAME SETUP ---

pygame.init()
screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
pygame.display.set_caption('kk23acu TIC-TAC-TOE AI')
screen.fill( BG_COLOR )

# --- FONTS ---
FONT_PATH = "/Users/kyawlinnkhant/Downloads/mini project/jujutsu-kaisen/Jujutsu Kaisen.ttf"  # Path to your custom font file

# Define commonly used font sizes
FONT_TITLE = pygame.font.Font(FONT_PATH, 80)  # Large font for titles
FONT_TEXT = pygame.font.Font(FONT_PATH, 40)  # Standard font for text
FONT_SMALL = pygame.font.Font(FONT_PATH, 30)  # Smaller font for error messages or instructions


def render_text_with_outline(font, text, color, outline_color, position):
    """Renders text with a thin, dim outline effect."""
    x, y = position
    outline_offset = 1  # Thin outline effect

    # Draw the outline (rendering the text slightly offset in all directions)
    for dx in [-outline_offset, 0, outline_offset]:
        for dy in [-outline_offset, 0, outline_offset]:
            if dx != 0 or dy != 0:  # Skip the center (original text)
                outline_text = font.render(text, True, outline_color)
                screen.blit(outline_text, (x + dx, y + dy))

    # Draw the main text
    main_text = font.render(text, True, color)
    screen.blit(main_text, (x, y))

def welcome_screen():
    player_name = ""
    error_message = ""  # Store error message if the user tries to proceed without a name

    while True:
        screen.fill(BG_COLOR)

        # Title with thin and dim yellow outline
        title_font = FONT_TITLE
        title_text = "KLK's TIC-TAC-TOE"
        title_position = (WIDTH // 2 - title_font.render(title_text, True, (0, 0, 0)).get_width() // 2, HEIGHT // 4)
        render_text_with_outline(
            title_font,
            title_text,
            (0, 0, 0),  # Black text
            (204, 204, 102),  # Dim yellow outline
            title_position
        )

        # Input box (centered)
        input_box = pygame.Rect(WIDTH // 4, HEIGHT // 2, WIDTH // 2, 60)
        pygame.draw.rect(screen, (0, 0, 0), input_box)  # Black box for JJK theme
        pygame.draw.rect(screen, CROSS_COLOR, input_box, 2)  # Red outline for the input box

        # Input text
        input_text = FONT_TEXT.render(player_name or "Enter Your Name", True, (255, 255, 255))
        screen.blit(input_text, (input_box.x + 10, input_box.y + (input_box.height - input_text.get_height()) // 2))

        # Error message (aligned below the input box)
        if error_message:
            error_font = FONT_SMALL
            error_text = error_font.render(error_message, True, (255, 0, 0))  # Red error message
            screen.blit(error_text, (WIDTH // 2 - error_text.get_width() // 2, input_box.y + input_box.height + 20))

        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if player_name.strip():  # Check if the name is not empty
                        return player_name.strip()
                    else:
                        error_message = "Please enter your name to proceed!"
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                else:
                    player_name += event.unicode


def choose_markers():
    while True:
        screen.fill(BG_COLOR)

        # Title with thin and dim yellow outline
        title_font = FONT_TITLE
        title_text = "Choose Markers"
        title_position = (WIDTH // 2 - title_font.render(title_text, True, (0, 0, 0)).get_width() // 2, HEIGHT // 5)
        render_text_with_outline(
            title_font,
            title_text,
            (0, 0, 0),  # Black text
            (204, 204, 102),  # Dim yellow outline
            title_position
        )

        # Buttons
        button_width = 180
        button_height = 90
        button_spacing = 70
        button_y = HEIGHT // 2 + 50

        x_button = pygame.Rect((WIDTH // 2 - button_spacing // 2) - button_width, button_y, button_width, button_height)
        o_button = pygame.Rect((WIDTH // 2 + button_spacing // 2), button_y, button_width, button_height)

        pygame.draw.rect(screen, CROSS_COLOR, x_button)
        pygame.draw.rect(screen, CIRC_COLOR, o_button)

        x_text = FONT_TITLE.render("X", True, (255, 255, 255))
        o_text = FONT_TITLE.render("O", True, (0, 0, 0))

        screen.blit(x_text, (x_button.x + (button_width - x_text.get_width()) // 2, x_button.y + (button_height - x_text.get_height()) // 2))
        screen.blit(o_text, (o_button.x + (button_width - o_text.get_width()) // 2, o_button.y + (button_height - o_text.get_height()) // 2))

        # Labels above buttons
        # Play as Yuji
        play_as_text = FONT_SMALL.render("Play as ", True, (255, 255, 255))  # White for "Play as"
        yuji_text = FONT_SMALL.render("Yuji", True, (LINE_COLOR))  # Red for "Yuji"
        screen.blit(play_as_text, (x_button.x + (button_width - (play_as_text.get_width() + yuji_text.get_width())) // 2,
                                   x_button.y - 50))
        screen.blit(yuji_text, (x_button.x + (button_width - (play_as_text.get_width() + yuji_text.get_width())) // 2 + play_as_text.get_width(),
                                x_button.y - 50))

        # Play as Mahito
        play_as_text_mahito = FONT_SMALL.render("Play as ", True, (255, 255, 255))  # White for "Play as"
        mahito_text = FONT_SMALL.render("Mahito", True, (YJ_COLOR))  # Blue for "Mahito"
        screen.blit(play_as_text_mahito, (o_button.x + (button_width - (play_as_text_mahito.get_width() + mahito_text.get_width())) // 2,
                                          o_button.y - 50))
        screen.blit(mahito_text, (o_button.x + (button_width - (play_as_text_mahito.get_width() + mahito_text.get_width())) // 2 + play_as_text_mahito.get_width(),
                                  o_button.y - 50))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if x_button.collidepoint(event.pos):
                    return 1
                if o_button.collidepoint(event.pos):
                    return 2

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:
                    return 1
                if event.key == pygame.K_o:
                    return 2

def select_difficulty():
    slider_value = 0
    dragging = False

    # Define spacing
    SPACING = 40  # Vertical space between elements

    # Define snap points and corresponding keys
    snap_points = [0, 25, 50, 75, 100]
    key_mapping = {
        pygame.K_1: 0,   # Key '1' for 0%
        pygame.K_2: 25,  # Key '2' for 25%
        pygame.K_3: 50,  # Key '3' for 50%
        pygame.K_4: 75,  # Key '4' for 75%
        pygame.K_5: 100  # Key '5' for 100%
    }

    while True:
        screen.fill(BG_COLOR)

        # Title with thin and dim yellow outline
        title_y = HEIGHT // 6
        title_font = FONT_TITLE
        title_text = "Select Difficulty"
        title_position = (WIDTH // 2 - title_font.render(title_text, True, (0, 0, 0)).get_width() // 2, HEIGHT // 6)
        render_text_with_outline(
            title_font,
            title_text,
            (0, 0, 0),  # Black text
            (204, 204, 102),  # Dim yellow outline
            title_position
        )


        # Slider
        slider_y = title_y + FONT_TITLE.get_height() + SPACING * 2  # Space between title and slider
        slider_rect = pygame.Rect(WIDTH // 6, slider_y, WIDTH * 2 // 3, 10)  # Slider line
        pygame.draw.rect(screen, CIRC_COLOR, slider_rect)

        # Knob
        knob_x = slider_rect.x + int((slider_value / 100) * slider_rect.width) - 10
        knob_rect = pygame.Rect(knob_x, slider_rect.y - 10, 20, 30)
        pygame.draw.rect(screen, (MHT_COLOR), knob_rect)  

        # Sims-like Markers
        marker_font = FONT_SMALL
        for percent in snap_points:
            marker_x = slider_rect.x + int((percent / 100) * slider_rect.width)

            # Draw markers
            pygame.draw.polygon(
                screen,
                CROSS_COLOR,
                [
                    (marker_x, slider_rect.y - 25),  # Top point
                    (marker_x - 10, slider_rect.y - 25),  # Bottom-left
                    (marker_x, slider_rect.y),  # Middle-bottom
                    (marker_x + 10, slider_rect.y - 25),  # Bottom-right
                ]
            )

            # Draw percentage labels below markers
            percent_text = marker_font.render(f"{percent}%", True, (255, 255, 255))
            screen.blit(percent_text, (marker_x - percent_text.get_width() // 2, slider_rect.y + SPACING // 2))

        # AI Percentage Text (below slider)
        ai_text_y = slider_y + SPACING * 2.5
        ai_text = FONT_TEXT.render(f"AI - {slider_value}%", True, (LINE_COLOR))
        screen.blit(ai_text, (WIDTH // 2 - ai_text.get_width() // 2, ai_text_y))

        # Confirm Button (below AI text)
        button_y = ai_text_y + SPACING * 2.5  # Space below AI percentage
        confirm_text = FONT_TEXT.render("Confirm", True, (255, 255, 255))
        confirm_button = pygame.Rect(
            WIDTH // 2 - confirm_text.get_width() // 2 - 10,
            button_y,
            confirm_text.get_width() + 20,  # Adjust width to fit text
            confirm_text.get_height() + 10  # Adjust height to fit text
        )
        pygame.draw.rect(screen, (187, 61, 56), confirm_button)
        screen.blit(confirm_text, (confirm_button.x + 10, confirm_button.y + 5))

        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:  # Proceed with Enter key
                    return slider_value
                if event.key in key_mapping:  # Allow number keys to select difficulty
                    slider_value = key_mapping[event.key]

            if event.type == pygame.MOUSEBUTTONDOWN:
                # Check if the Confirm button is clicked
                if confirm_button.collidepoint(event.pos):
                    return slider_value
                # Allow clicking anywhere on the slider bar
                elif slider_rect.collidepoint(event.pos):
                    mouse_x = event.pos[0]
                    slider_value = int((mouse_x - slider_rect.x) / slider_rect.width * 100)

            if event.type == pygame.MOUSEBUTTONUP:
                dragging = False  # Stop dragging the knob
                # Snap to the nearest point
                closest_point = min(
                    snap_points,
                    key=lambda p: abs(slider_value - p)
                )
                slider_value = closest_point

            if event.type == pygame.MOUSEBUTTONDOWN:
                if knob_rect.collidepoint(event.pos):
                    dragging = True  # Start dragging the knob

            if event.type == pygame.MOUSEMOTION and dragging:
                # Update knob position based on mouse position
                mouse_x = event.pos[0]
                knob_x = max(slider_rect.left, min(mouse_x, slider_rect.right))  # Clamp position
                slider_value = (knob_x - slider_rect.x) / slider_rect.width * 100  # Smooth movement

def post_game_screen(winner, scores, player_name, player_marker):
    while True:
        screen.fill(BG_COLOR)

        # Title with thin and dim yellow outline
        font = FONT_TITLE
        if winner == player_marker:
            title_text = f"{player_name} Wins!"
        elif winner == (2 if player_marker == 1 else 1):
            title_text = "AI Wins!"
        elif winner == 0:
            title_text = "It's a Tie!"
        else:
            title_text = "Game In Progress!"

        title_position = (WIDTH // 2 - font.render(title_text, True, (0, 0, 0)).get_width() // 2, HEIGHT // 7)
        render_text_with_outline(font, title_text, (0, 0, 0), (204, 204, 102), title_position)

        # Scores
        score_font = FONT_TEXT
        score_text = score_font.render(f"{player_name}: {scores['Player']}    Draw: {scores['Draw']}    AI: {scores['AI']}", True, (LINE_COLOR))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 3))

        # Buttons with wider spacing
        button_width = 150
        button_height = 80
        button_spacing = 100  # Increased spacing between buttons

        menu_button = pygame.Rect(WIDTH // 2 - (button_width + button_spacing), HEIGHT // 2, button_width, button_height)
        restart_button = pygame.Rect(WIDTH // 2 - button_width // 2, HEIGHT // 2, button_width, button_height)
        exit_button = pygame.Rect(WIDTH // 2 + button_spacing, HEIGHT // 2, button_width, button_height)

        # Draw buttons
        pygame.draw.rect(screen, (87, 86, 102), menu_button)  # Gray for Menu
        pygame.draw.rect(screen, (187, 61, 56), restart_button)  # Deep red for Restart
        pygame.draw.rect(screen, (50, 50, 50), exit_button)  # Black for Exit

        # Button text
        menu_text = FONT_TEXT.render("Menu", True, (255, 255, 255))
        restart_text = FONT_TEXT.render("Rematch", True, (255, 255, 255))
        exit_text = FONT_TEXT.render("Exit", True, (255, 255, 255))

        # Align text within buttons
        screen.blit(menu_text, (menu_button.x + (menu_button.width - menu_text.get_width()) // 2,
                                menu_button.y + (menu_button.height - menu_text.get_height()) // 2))
        screen.blit(restart_text, (restart_button.x + (restart_button.width - restart_text.get_width()) // 2,
                                   restart_button.y + (restart_button.height - restart_text.get_height()) // 2))
        screen.blit(exit_text, (exit_button.x + (exit_button.width - exit_text.get_width()) // 2,
                                exit_button.y + (exit_button.height - exit_text.get_height()) // 2))

        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if menu_button.collidepoint(event.pos):
                    return "menu"
                if restart_button.collidepoint(event.pos):
                    return "restart"
                if exit_button.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()
    

# --- CLASSES ---

class Board:

    def __init__(self):
        self.squares = np.zeros( (ROWS, COLS) )
        self.empty_sqrs = self.squares # [squares]
        self.marked_sqrs = 0

    def final_state(self, show=False):
        '''
            @return 0 if there is no win yet
            @return 1 if player 1 wins
            @return 2 if player 2 wins
        '''

        # vertical wins
        for col in range(COLS):
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                if show:
                    color = YJ_COLOR if self.squares[0][col] == 2 else MHT_COLOR
                    iPos = (col * SQSIZE + SQSIZE // 2, 20)
                    fPos = (col * SQSIZE + SQSIZE // 2, HEIGHT - 20)
                    pygame.draw.line(screen, color, iPos, fPos, LINE_WIDTH)
                return self.squares[0][col]

        # horizontal wins
        for row in range(ROWS):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                if show:
                    color = YJ_COLOR if self.squares[row][0] == 2 else MHT_COLOR
                    iPos = (20, row * SQSIZE + SQSIZE // 2)
                    fPos = (WIDTH - 20, row * SQSIZE + SQSIZE // 2)
                    pygame.draw.line(screen, color, iPos, fPos, LINE_WIDTH)
                return self.squares[row][0]

        # desc diagonal (top-left to bottom-right)
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            if show:
                color = YJ_COLOR if self.squares[1][1] == 2 else MHT_COLOR
                iPos = (20, 20)
                fPos = (WIDTH - 20, HEIGHT - 20)
                pygame.draw.line(screen, color, iPos, fPos, LINE_WIDTH)
            return self.squares[1][1]

        # asc diagonal (bottom-left to top-right)
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            if show:
                color = (YJ_COLOR if self.squares[1][1] == 2 else MHT_COLOR)
                iPos = (20, HEIGHT - 20)
                fPos = (WIDTH - 20, 20)
                pygame.draw.line(screen, color, iPos, fPos, LINE_WIDTH)
            return self.squares[1][1]

        # no win yet
        return 0


    def mark_sqr(self, row, col, player):
        self.squares[row][col] = player
        self.marked_sqrs += 1

    def empty_sqr(self, row, col):
        return self.squares[row][col] == 0

    def get_empty_sqrs(self):
        empty_sqrs = []
        for row in range(ROWS):
            for col in range(COLS):
                if self.empty_sqr(row, col):
                    empty_sqrs.append( (row, col) )
        
        return empty_sqrs

    def isfull(self):
        return self.marked_sqrs == 9

    def isempty(self):
        return self.marked_sqrs == 0

class AI:
    def __init__(self, level=100, player=2):
        """
        Initializes the AI player.
        Args:
            level (int): The difficulty level (0-100) of the AI.
            player (int): The symbol assigned to the AI (1 for X, 2 for O).
        """
        self.level = level  # Difficulty level (0-100)
        self.player = player  # AI's marker (1 for X, 2 for O)
        self.opponent = 1 if player == 2 else 2  # Opponent's marker

    def evaluate_board(self, board):
        """
        Evaluates the board to assign a score with priority for blocking and winning.
        Args:
            board (Board): The current game board.
        Returns:
            int: A heuristic score for the board.
        """
        WIN_SCORE = 100
        BLOCK_SCORE = 50 if self.level >= 75 else 20  # Reduced blocking score for lower levels
        TWO_IN_ROW_SCORE = 10
        CORNER_BONUS = 3
        CENTER_BONUS = 5
        score = 0

        # Evaluate rows
        for row in range(ROWS):
            row_sum = sum(board.squares[row])
            if row_sum == self.player * 3:
                return WIN_SCORE
            elif row_sum == self.opponent * 3:
                return -WIN_SCORE
            elif row_sum == self.player * 2 and 0 in board.squares[row]:
                score += TWO_IN_ROW_SCORE
            elif row_sum == self.opponent * 2 and 0 in board.squares[row]:
                score -= BLOCK_SCORE

        # Evaluate columns
        for col in range(COLS):
            col_sum = sum(board.squares[:, col])
            if col_sum == self.player * 3:
                return WIN_SCORE
            elif col_sum == self.opponent * 3:
                return -WIN_SCORE
            elif col_sum == self.player * 2 and 0 in board.squares[:, col]:
                score += TWO_IN_ROW_SCORE
            elif col_sum == self.opponent * 2 and 0 in board.squares[:, col]:
                score -= BLOCK_SCORE

        # Evaluate diagonals
        main_diag_sum = sum(board.squares[i][i] for i in range(ROWS))
        anti_diag_sum = sum(board.squares[i][ROWS - 1 - i] for i in range(ROWS))
        if main_diag_sum == self.player * 3 or anti_diag_sum == self.player * 3:
            return WIN_SCORE
        if main_diag_sum == self.opponent * 3 or anti_diag_sum == self.opponent * 3:
            return -WIN_SCORE
        if main_diag_sum == self.player * 2 and 0 in [board.squares[i][i] for i in range(ROWS)]:
            score += TWO_IN_ROW_SCORE
        if main_diag_sum == self.opponent * 2 and 0 in [board.squares[i][i] for i in range(ROWS)]:
            score -= BLOCK_SCORE

        # Bonus for corners and center
        corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
        center = (1, 1)
        for (row, col) in corners:
            if board.squares[row][col] == self.player:
                score += CORNER_BONUS
            elif board.squares[row][col] == self.opponent:
                score -= CORNER_BONUS
        if board.squares[center[0]][center[1]] == self.player:
            score += CENTER_BONUS
        elif board.squares[center[0]][center[1]] == self.opponent:
            score -= CENTER_BONUS

        return score

    def minimax(self, board, depth, maximizing, alpha, beta):
        """
        Implements the minimax algorithm with alpha-beta pruning.
        Args:
            board (Board): The current game board.
            depth (int): Remaining depth of recursion.
            maximizing (bool): True if AI's turn, False if opponent's turn.
            alpha (int): Alpha value for pruning (best for maximizing).
            beta (int): Beta value for pruning (best for minimizing).
        Returns:
            tuple: (evaluation score, best move (row, col)).
        """
        case = board.final_state()
        if case == self.player:
            return 10 - depth, None
        if case == self.opponent:
            return depth - 10, None
        if board.isfull():
            return 0, None

        best_move = None
        if maximizing:
            max_eval = -float('inf')
            for (row, col) in board.get_empty_sqrs():
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, self.player)
                eval, _ = self.minimax(temp_board, depth - 1, False, alpha, beta)
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row, col)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
            return max_eval, best_move
        else:
            min_eval = float('inf')
            for (row, col) in board.get_empty_sqrs():
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, self.opponent)
                eval, _ = self.minimax(temp_board, depth - 1, True, alpha, beta)
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row, col)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
            return min_eval, best_move

    def rnd(self, board):
        """
        Chooses a move, with probabilistic blocking based on difficulty.
        Args:
            board (Board): The current game board.
        Returns:
            tuple: A prioritized (row, col) move.
        """
        # Add probabilistic blocking based on AI level
        if random.randint(0, 100) < self.level:  # Adjust chance of blocking based on level
            for (row, col) in board.get_empty_sqrs():
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, self.opponent)
                if temp_board.final_state() == self.opponent:  # If this move blocks a win
                    return (row, col)

        # Otherwise, prioritize strategic positions
        priority_moves = [
            (1, 1), (0, 0), (0, 2), (2, 0), (2, 2),
            (0, 1), (1, 0), (1, 2), (2, 1)
        ]
        empty_sqrs = board.get_empty_sqrs()
        for move in priority_moves:
            if move in empty_sqrs:
                return move

        # If no strategic or blocking move is found, choose randomly
        return random.choice(empty_sqrs)

    def eval(self, main_board):
        """
        Evaluates the AI's next move based on the difficulty level.
        Args:
            main_board (Board): The current game board.
        Returns:
            tuple: The chosen move (row, col).
        """
        remaining_moves = len(main_board.get_empty_sqrs())
        depth = remaining_moves if remaining_moves < 9 else 9

        if self.level == 0:  # Completely random for 0% AI
            return random.choice(main_board.get_empty_sqrs())
        
        if random.randint(0, 100) < self.level:  # Strategic move
            _, move = self.minimax(main_board, depth=depth, maximizing=True, alpha=-float('inf'), beta=float('inf'))
        else:
            # Random move with basic blocking logic
            move = self.rnd(main_board)
        return move

class Game:

    def __init__(self, player_name, player_marker, difficulty):
        self.player_name = player_name  # Store the player's name
        self.player_marker = player_marker  # Store the player's marker (1 for X, 2 for O)
        self.difficulty = difficulty  # Store the AI difficulty (0 for easy, 1 for hard)
        
        self.board = Board()
        self.ai = AI(level=difficulty, player=2 if player_marker == 1 else 1)  # Assign AI player
        self.player = 1  # Player 1 always starts
        self.running = True
        self.gamemode = 'ai'  # Default to AI mode
        self.show_lines()

    # --- DRAW METHODS ---

    def show_lines(self):
        # Background
        screen.fill(BG_COLOR)

        # Draw a yellowish outline for each tile (like in the menu screen)
        outline_color = (204, 204, 102)  # Yellowish outline
        outline_thickness = 4  # Thickness of the outline

        for row in range(ROWS):
            for col in range(COLS):
                # Define the rectangle for each tile
                tile_rect = pygame.Rect(col * SQSIZE, row * SQSIZE, SQSIZE, SQSIZE)
                # Draw the rectangle outline
                pygame.draw.rect(screen, outline_color, tile_rect, outline_thickness)

        # Draw vertical lines
        pygame.draw.line(screen, LINE_COLOR, (SQSIZE, 0), (SQSIZE, HEIGHT), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (WIDTH - SQSIZE, 0), (WIDTH - SQSIZE, HEIGHT), LINE_WIDTH)

        # Draw horizontal lines
        pygame.draw.line(screen, LINE_COLOR, (0, SQSIZE), (WIDTH, SQSIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT - SQSIZE), (WIDTH, HEIGHT - SQSIZE), LINE_WIDTH)



    def draw_fig(self, row, col):
        """
        Draws X or O on the board using the custom font and the appropriate color.
        """
        # Calculate the center of the grid square
        center_x = col * SQSIZE + SQSIZE // 2
        center_y = row * SQSIZE + SQSIZE // 2

        # Adjust the font size dynamically based on square size
        font_size = SQSIZE - 40  # Adjust to ensure padding within the square
        font = pygame.font.Font(FONT_PATH, font_size)

        if self.player == 1:  # Player X
            text = font.render("X", True, CROSS_COLOR)  # Render X with red color
        else:  # Player O
            text = font.render("O", True, CIRC_COLOR)  # Render O with blue color

        # Get the text's rectangle and center it within the square
        text_rect = text.get_rect(center=(center_x, center_y))
        screen.blit(text, text_rect)


    def make_move(self, row, col):
        self.board.mark_sqr(row, col, self.player)
        self.draw_fig(row, col)
        self.next_turn()

    def next_turn(self):
        self.player = self.player % 2 + 1

    def change_gamemode(self):
        self.gamemode = 'ai' if self.gamemode == 'pvp' else 'pvp'

    def isover(self):
        return self.board.final_state(show=True) != 0 or self.board.isfull()

    def reset(self):
        self.__init__(self.player_name, self.player_marker, self.difficulty)

    def get_winner(self):
        """
        Determine the winner based on the board's final state.
        Returns:
            1 if Player 1 wins,
            2 if Player 2 (AI) wins,
            0 for a draw.
        """
        final_state = self.board.final_state()
        if final_state:
            return final_state  # Return 1 for Player 1 or 2 for Player 2
        if self.board.isfull():
            return 0  # Draw
        return None  # Game is not yet over

    def play(self):
        while self.running:
            # Main game loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    row = pos[1] // SQSIZE
                    col = pos[0] // SQSIZE

                    # Player's move (using mouse click)
                    if self.board.empty_sqr(row, col) and self.running and self.player == self.player_marker:
                        self.make_move(row, col)

                        if self.isover():
                            # Add a brief delay before showing the post-game screen
                            pygame.display.update()  # Ensure the final move is visible
                            pygame.time.delay(2000)  # 2-second delay
                            self.running = False

                if event.type == pygame.KEYDOWN:
                    # Map keyboard keys 1-9 to board positions
                    key_mapping = {
                        pygame.K_1: (0, 0),   
                        pygame.K_2: (0, 1),   
                        pygame.K_3: (0, 2), 
                        pygame.K_4: (1, 0),  
                        pygame.K_5: (1, 1),  
                        pygame.K_6: (1, 2),  
                        pygame.K_7: (2, 0),  
                        pygame.K_8: (2, 1),  
                        pygame.K_9: (2, 2),  
                    }

                    if event.key in key_mapping and self.running and self.player == self.player_marker:
                        row, col = key_mapping[event.key]

                        # Player's move (using keyboard)
                        if self.board.empty_sqr(row, col):
                            self.make_move(row, col)

                            if self.isover():
                                # Add a brief delay before showing the post-game screen
                                pygame.display.update()  # Ensure the final move is visible
                                pygame.time.delay(2000)  # 2-second delay
                                self.running = False

            # AI's turn
            if self.gamemode == 'ai' and self.player == self.ai.player and self.running:
                pygame.display.update()
                row, col = self.ai.eval(self.board)
                self.make_move(row, col)

                if self.isover():
                    # Add a brief delay before showing the post-game screen
                    pygame.display.update()  # Ensure the final move is visible
                    pygame.time.delay(2000)  # 2-second delay
                    self.running = False

            pygame.display.update()


def main():
    scores = {"Player": 0, "AI": 0, "Draw": 0}  # Initialize scores

    player_name = welcome_screen()
    player_marker = choose_markers()
    difficulty = select_difficulty()  # Use the updated function

    while True:
        game = Game(player_name, player_marker, difficulty)  # Pass arguments to Game
        game.play()

        # Get the winner after the game ends
        winner = game.get_winner()

        # Update scores after the game ends
        if winner == player_marker:
            scores["Player"] += 1
        elif winner == (2 if player_marker == 1 else 1):
            scores["AI"] += 1
        elif winner == 0:
            scores["Draw"] += 1


        # Show the post-game screen with scores
        post_game_action = post_game_screen(winner, scores, player_name, player_marker)
        if post_game_action == "menu":
            main()  # Restart the main menu
        elif post_game_action == "restart":
            continue  # Restart the game
        elif post_game_action == "exit":
            break

main()
