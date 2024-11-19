import copy
import sys
import pygame
import random
import numpy as np
import time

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

BG_COLOR = (40, 45, 63)
RED_COLOR = (199, 56, 60)
PINK_COLOR = (221, 150, 154)
SKIN_COLOR = (243, 202, 172)
BLACK_COLOR = (44, 53, 43)
X_COLOR = (107, 156, 244)
O_COLOR = (223, 118, 187)
STRIKE_COLOR = (149, 6, 6)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('TIC TAC TOE AI')
screen.fill(BG_COLOR)
font_path = "/Users/kyawlinnkhant/Downloads/mini project/komika_axis/KOMIKAX_.ttf"
font_size = 30
font_big = 50

def create_button(text, center_x, center_y, padding_x=15, padding_y=15, color=RED_COLOR, hover_color=(150, 200, 200)):
    font = pygame.font.Font(font_path, font_size)
    text_surface = font.render(text, True, (0, 0, 0))
    text_rect = text_surface.get_rect(center=(center_x, center_y))

    # Calculate button size based on text size and minimal padding
    button_width = text_rect.width + padding_x * 2
    button_height = text_rect.height + padding_y * 2
    button_rect = pygame.Rect(center_x - button_width // 2, center_y - button_height // 2, button_width, button_height)

    # Check if the mouse is over the button and set colors accordingly
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if button_rect.collidepoint(mouse):
        pygame.draw.rect(screen, hover_color, button_rect, border_radius=5)
        if click[0] == 1:
            return True
    else:
        pygame.draw.rect(screen, color, button_rect, border_radius=5)

    # Draw the text on top of the button background
    screen.blit(text_surface, text_rect)
    return False

def input_box(x, y, w, h, text=''):
    font = pygame.font.Font(font_path, font_size)
    input_active = True  # Start active by default
    color = RED_COLOR  
    rect = pygame.Rect(x, y, w, h)

    while input_active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    input_active = False  # Exit the loop to end input
                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]
                else:
                    text += event.unicode

        # Render the text
        txt_surface = font.render(text, True, PINK_COLOR)
        rect.w = max(w, txt_surface.get_width() + 10)
        
        # Draw the input box and text
        screen.fill(BLACK_COLOR, rect)  # Clear previous text
        screen.blit(txt_surface, (rect.x + 5, rect.y + (rect.h - txt_surface.get_height()) // 2))
        pygame.draw.rect(screen, color, rect, 2)
        pygame.display.flip()

    return text  # Return the inputted name when "Enter" is pressed


def mode_selection():
    """Displays mode selection screen and returns the chosen game mode."""
    screen.fill(BG_COLOR)
    font = pygame.font.Font(font_path, font_big)
    
    # Title text for "TIC-TAC-TOE!"
    title_text = font.render("TIC -TAC -TOE !!!", True, PINK_COLOR)
    title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 4))
    screen.blit(title_text, title_rect)
    pygame.display.flip()

    while True:
        # Display buttons for mode selection
        pvp_clicked = create_button("Player vs Player", WIDTH // 2, HEIGHT // 2)
        ai_clicked = create_button("Player vs AI", WIDTH // 2, HEIGHT // 2 + 100)
        exit_clicked = create_button("Exit", WIDTH // 2, HEIGHT // 2 + 200)

        pygame.display.flip()

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Determine selected mode
        if pvp_clicked:
            return 'pvp'
        elif ai_clicked:
            return 'ai'
        elif exit_clicked:
            pygame.quit()
            sys.exit()


def difficulty_screen():
    screen.fill(BG_COLOR)
    font = pygame.font.Font(font_path, font_big)
    
    # Render and display the title
    title_text = font.render("Select Difficulty !", True, PINK_COLOR)
    title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 4))
    screen.blit(title_text, title_rect)
    
    # Define slider properties
    slider_x = WIDTH // 6  # Start the slider further to the left
    slider_y = HEIGHT // 2.1  # Raise the slider on the screen
    slider_width = WIDTH // 1.5  # Increase the slider width
    slider_height = 15  # Keep the slider bar thick
    slider_rect = pygame.Rect(slider_x, slider_y - slider_height // 2, slider_width, slider_height)
    slider_color = RED_COLOR
    slider_knob_color = SKIN_COLOR
    knob_radius = 20  # Keep the knob size larger for visibility
    knob_x = slider_x  # Initial position of the knob
    knob_dragging = False  # Track whether the knob is being dragged

    # Define snapping points and difficulty levels
    difficulty_levels = [0, 20, 40, 60, 80, 100]  # Difficulty percentages
    snap_points = [(slider_x + i * slider_width // (len(difficulty_levels) - 1)) for i in range(len(difficulty_levels))]
    selected_difficulty = 0  # Default selection
    
    pygame.display.flip()  # Initial display update
    
    while True:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                
                # Check if the knob is clicked
                if ((mouse_x - knob_x) ** 2 + (mouse_y - slider_y) ** 2) <= knob_radius ** 2:
                    knob_dragging = True

                # Check if the user clicked on the slider bar (but not the knob)
                elif slider_rect.collidepoint(mouse_x, mouse_y):
                    # Move knob to the nearest snap point based on click position
                    closest_point = min(snap_points, key=lambda point: abs(point - mouse_x))
                    knob_x = closest_point
                    selected_difficulty = difficulty_levels[snap_points.index(closest_point)]
            
            if event.type == pygame.MOUSEBUTTONUP:
                # Release the knob and snap it to the nearest point
                knob_dragging = False
                # Find the closest snap point
                closest_point = min(snap_points, key=lambda point: abs(point - knob_x))
                knob_x = closest_point
                # Set the selected difficulty based on snap point
                selected_difficulty = difficulty_levels[snap_points.index(closest_point)]
            
            if event.type == pygame.MOUSEMOTION and knob_dragging:
                # Drag the knob within slider bounds
                knob_x = max(slider_x, min(slider_x + slider_width, event.pos[0]))

        # Clear the screen for each frame
        screen.fill(BG_COLOR)
        screen.blit(title_text, title_rect)

        # Draw the slider bar
        pygame.draw.rect(screen, slider_color, slider_rect)
        
        # Draw larger round markers with labels at each snap point
        font_small = pygame.font.Font(None, 30)  # Smaller font for labels
        for i, point in enumerate(snap_points):
            pygame.draw.circle(screen, PINK_COLOR, (point, slider_y), 10)  # Larger round marker for visibility
            # Draw the difficulty label below each marker
            label = font_small.render(f"{difficulty_levels[i]}%", True, PINK_COLOR)
            label_rect = label.get_rect(center=(point, slider_y + 35))
            screen.blit(label, label_rect)
        
        # Draw the slider knob
        pygame.draw.circle(screen, slider_knob_color, (knob_x, slider_y), knob_radius)
        
        # Display the selected difficulty percentage
        difficulty_text = font.render(f"Difficulty: {selected_difficulty}%", True, PINK_COLOR)
        font = pygame.font.Font(font_path, font_size)
        difficulty_rect = difficulty_text.get_rect(center=(WIDTH // 2, slider_y + 100))
        screen.blit(difficulty_text, difficulty_rect)

        # Draw a button to confirm the selection
        if create_button("Confirm", WIDTH // 2, slider_y + 200):
            return selected_difficulty
        
        pygame.display.flip()  # Update display


def initialize_game(game_mode):
    """Displays name input and difficulty selection based on game mode."""
    screen.fill(BG_COLOR)
    font = pygame.font.Font(font_path, font_big)
    title_text = font.render("Enter Your Name !!!", True, PINK_COLOR)
    title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 4))

    player1_name, player2_name, level = "", "", None  # Initialize variables
    
    font = pygame.font.Font(font_path, font_size)
    if game_mode == 'pvp':
        # Input for Player 1 and Player 2 names
        while True:
            screen.fill(BG_COLOR)
            screen.blit(title_text, title_rect)
            player1_label = font.render("Player 1:", True, PINK_COLOR)
            screen.blit(player1_label, (WIDTH // 2 - 150, HEIGHT // 2 - 50))

            # Input Player 1 name
            player1_name = input_box(WIDTH // 2 - 150, HEIGHT // 2, 300, 60, player1_name)
            
            if player1_name:
                screen.fill(BG_COLOR)
                screen.blit(title_text, title_rect)
                screen.blit(player1_label, (WIDTH // 2 - 150, HEIGHT // 2 - 50))
                player1_name_display = font.render(f"{player1_name}", True, PINK_COLOR)
                screen.blit(player1_name_display, (WIDTH // 2 + 20, HEIGHT // 2 - 50))

                player2_label = font.render("Player 2:", True, PINK_COLOR)
                screen.blit(player2_label, (WIDTH // 2 - 150, HEIGHT // 2 + 50))
                pygame.display.flip()
                
                # Input Player 2 name
                player2_name = input_box(WIDTH // 2 - 150, HEIGHT // 2 + 100, 300, 60)

                if player2_name:
                    break

    elif game_mode == 'ai':
        # PvE Mode: Input Player name and select difficulty
        screen.fill(BG_COLOR)
        screen.blit(title_text, title_rect)
        player1_label = font.render("Your Name:", True, PINK_COLOR)
        screen.blit(player1_label, (WIDTH // 2 - 150, HEIGHT // 2 - 50))
        pygame.display.flip()
        
        player1_name = input_box(WIDTH // 2 - 150, HEIGHT // 2, 300, 60)
        
        # Proceed to difficulty selection
        level = difficulty_screen()

    return game_mode, level, player1_name, player2_name


def post_game_screen():
    screen.fill(BG_COLOR)

    # Draw a dim overlay
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    # Display "Game Over" text
    font = pygame.font.Font(font_path, font_big)
    text = "Game Over !!!"
    text_surface = font.render(text, True, PINK_COLOR)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 3))
    screen.blit(text_surface, text_rect)

    # Button colors
    button_color = RED_COLOR
    hover_color = (150, 200, 200)
    
    pygame.display.flip()  # Update display initially to show overlay and text

    # Button labels and positions
    buttons = [
        ("Main Menu", WIDTH // 2, HEIGHT // 2 + 20),
        ("Restart", WIDTH // 2, HEIGHT // 2 + 120),
        ("Exit", WIDTH // 2, HEIGHT // 2 + 220)
    ]
    
    while True:
        # Draw each button and check if it is clicked
        for text, x, y in buttons:
            # Increase padding specifically for the "Main Menu" button
            padding_x = 30 if text == "Main Menu" else 20
            if create_button(text, x, y, padding_x=padding_x, padding_y=15, color=button_color, hover_color=hover_color):
                if text == "Main Menu":
                    return "main_menu"
                elif text == "Restart":
                    return "restart"
                elif text == "Exit":
                    return "exit"

        pygame.display.flip()  # Update display for each frame

        # Event loop to handle quitting
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


class Board:

    def __init__(self):
        self.squares = np.zeros((ROWS, COLS))  # 3x3 board initialized with zeros
        self.marked_sqrs = 0  # Keeps track of marked squares

    def final_state(self, game, show=False):
        '''
            @return 0 if there is no win yet
            @return 1 if player 1 wins
            @return 2 if player 2 wins
        '''
        def animate_line(start_pos, end_pos, color, width, duration=1000):
            """
            Animates a line being drawn between two points over a specified duration.
            """
            steps = 50  # Number of steps in the animation
            for i in range(steps + 1):
                # Interpolate position
                current_x = start_pos[0] + (end_pos[0] - start_pos[0]) * (i / steps)
                current_y = start_pos[1] + (end_pos[1] - start_pos[1]) * (i / steps)

                # Redraw the game state (board and current marks)
                game.show_lines()  # Redraw the grid
                for row in range(ROWS):
                    for col in range(COLS):
                        if self.squares[row][col] == 1:
                            game.draw_fig(row, col, player=1)  # Draw Player 1's marks
                        elif self.squares[row][col] == 2:
                            game.draw_fig(row, col, player=2)  # Draw Player 2's marks

                # Draw the strike-through animation
                pygame.draw.line(screen, color, start_pos, (current_x, current_y), width)
                pygame.display.flip()  # Update display
                pygame.time.delay(duration // steps)  # Delay for smooth animation

        # Vertical wins
        for col in range(COLS):
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                if show:
                    color = STRIKE_COLOR
                    start_pos = (col * SQSIZE + SQSIZE // 2, 20)
                    end_pos = (col * SQSIZE + SQSIZE // 2, HEIGHT - 20)
                    animate_line(start_pos, end_pos, color, LINE_WIDTH)
                return self.squares[0][col]

        # Horizontal wins
        for row in range(ROWS):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                if show:
                    color = STRIKE_COLOR
                    start_pos = (20, row * SQSIZE + SQSIZE // 2)
                    end_pos = (WIDTH - 20, row * SQSIZE + SQSIZE // 2)
                    animate_line(start_pos, end_pos, color, LINE_WIDTH)
                return self.squares[row][0]

        # Descending diagonal win
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            if show:
                color = STRIKE_COLOR
                start_pos = (20, 20)
                end_pos = (WIDTH - 20, HEIGHT - 20)
                animate_line(start_pos, end_pos, color, CROSS_WIDTH)
            return self.squares[1][1]

        # Ascending diagonal win
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            if show:
                color = STRIKE_COLOR
                start_pos = (20, HEIGHT - 20)
                end_pos = (WIDTH - 20, 20)
                animate_line(start_pos, end_pos, color, CROSS_WIDTH)
            return self.squares[1][1]

        # No win yet
        return 0


    def mark_sqr(self, row, col, player):
        """Mark a square for the player (1 or 2) and increase the marked squares count."""
        self.squares[row][col] = player
        self.marked_sqrs += 1

    def empty_sqr(self, row, col):
        """Check if a specific square is empty."""
        return self.squares[row][col] == 0

    def get_empty_sqrs(self):
        """Return a list of all empty squares as (row, col) tuples."""
        empty_sqrs = []
        for row in range(ROWS):
            for col in range(COLS):
                if self.empty_sqr(row, col):
                    empty_sqrs.append((row, col))
        return empty_sqrs

    def isfull(self):
        """Check if the board is completely filled with no empty squares."""
        return self.marked_sqrs == 9
    

class AI:

    def __init__(self, difficulty=20, player=2):
        self.difficulty = difficulty  # Difficulty level (0-100)
        self.player = player  # AI player (default is player 2)
        self.memo = {}  # Cache for minimax evaluations (state-based)

    def rnd(self, board):
        """Select a random move from available empty squares."""
        empty_sqrs = board.get_empty_sqrs()
        idx = random.randrange(len(empty_sqrs))
        return empty_sqrs[idx]

    def minimax(self, board, maximizing, depth, max_depth):
        """Improved minimax algorithm with depth control and memoization."""
        # Hashable state representation for memoization
        board_state = tuple(map(tuple, board.squares))
        if (board_state, maximizing, depth) in self.memo:
            return self.memo[(board_state, maximizing, depth)]

        case = board.final_state()
        if case == 1:
            return 1, None
        if case == 2:
            return -1, None
        if board.isfull() or depth >= max_depth:  # Tie or max depth reached
            return 0, None

        # Recursive minimax evaluation
        best_move = None
        if maximizing:
            max_eval = -float('inf')
            for (row, col) in board.get_empty_sqrs():
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, 1)
                eval = self.minimax(temp_board, False, depth + 1, max_depth)[0]
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row, col)
            self.memo[(board_state, maximizing, depth)] = (max_eval, best_move)
            return max_eval, best_move
        else:
            min_eval = float('inf')
            for (row, col) in board.get_empty_sqrs():
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, self.player)
                eval = self.minimax(temp_board, True, depth + 1, max_depth)[0]
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row, col)
            self.memo[(board_state, maximizing, depth)] = (min_eval, best_move)
            return min_eval, best_move

    def eval(self, main_board):
        """Decide on a move based on difficulty (weighted randomness and minimax)."""
        random_chance = 100 - self.difficulty  # Random move probability
        max_depth = self.difficulty // 20 + 1  # Depth scales with difficulty (1-6)

        if random.randint(0, 100) < random_chance:
            return self.rnd(main_board)  # Use random move
        else:
            _, move = self.minimax(main_board, False, 0, max_depth)  # Minimax with depth control
            return move


def main():
    # Start the game by displaying the menu screen and getting initial settings
    game_mode, level, player1_name, player2_name = mode_selection()
    
    # Initialize the game with the chosen settings
    game = Game(player1_name, player2_name)
    game.gamemode = game_mode
    game.ai = AI(level=level)
    board = game.board
    ai = game.ai
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                # Change game mode or reset game with keyboard inputs
                if event.key == pygame.K_g:
                    game.change_gamemode()
                if event.key == pygame.K_r:
                    reset_game(game, game_mode, level, player1_name, player2_name)
                    game_over = False

                # Set AI difficulty level via number keys
                if event.key == pygame.K_0:
                    ai.level = 0
                if event.key == pygame.K_1:
                    ai.level = 1
                if event.key == pygame.K_2:
                    ai.level = 2

            # Handle player moves on mouse click if game is running
            if event.type == pygame.MOUSEBUTTONDOWN and game.running:
                pos = event.pos
                row = pos[1] // SQSIZE
                col = pos[0] // SQSIZE
                if board.empty_sqr(row, col):
                    game.make_move(row, col)
                    if game.isover():
                        game.running = False
                        game_over = True

        # AI's turn if game is in 'ai' mode and it is AI's move
        if game.gamemode == 'ai' and game.player == ai.player and game.running:
            pygame.display.update()
            row, col = ai.eval(board)
            game.make_move(row, col)
            if game.isover():
                game.running = False
                game_over = True

        # Display the winner and show post-game options if game is over
        if game_over:
            game.display_winner()
            pygame.display.update()
            pygame.time.delay(3000)

            # Capture choice from post-game screen
            choice = post_game_screen()

            if choice == "new_game":
                reset_game(game, game_mode, level, player1_name, player2_name)
                game_over = False
            elif choice == "exit":
                pygame.quit()
                sys.exit()

        pygame.display.update()

def reset_game(game, game_mode, level, player1_name, player2_name):
    """
    Helper function to reset the game state for a new game.
    """
    game.__init__(player1_name, player2_name)  # Reinitialize the game with the same player names
    game.gamemode = game_mode  # Set the game mode to the chosen mode
    game.ai = AI(level=level)  # Reinitialize the AI with the selected difficulty
    game.running = True  # Set game to active
    game.show_lines()  # Redraw the game board lines


class Game:

    def __init__(self, player1_name="Player 1", player2_name="Player 2"):
        self.board = Board()
        self.ai = AI()
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player = 1
        self.gamemode = 'ai'
        self.running = True
        self.winner = None
        self.blink = True
        self.blink_timer = 0
        self.player1_score = 0  # Initialize Player 1 score
        self.ai_score = 0       # Initialize AI score
        screen.fill(BG_COLOR)  # Clear the screen to the background color
        self.show_lines()  # Redraw the board lines
        pygame.display.update()  # Update the display to show the reset board


    def show_lines(self):
        # Draw the board lines
        screen.fill(BG_COLOR)
        pygame.draw.line(screen, RED_COLOR, (SQSIZE, 0), (SQSIZE, HEIGHT), LINE_WIDTH)
        pygame.draw.line(screen, RED_COLOR, (WIDTH - SQSIZE, 0), (WIDTH - SQSIZE, HEIGHT), LINE_WIDTH)
        pygame.draw.line(screen, RED_COLOR, (0, SQSIZE), (WIDTH, SQSIZE), LINE_WIDTH)
        pygame.draw.line(screen, RED_COLOR, (0, HEIGHT - SQSIZE), (WIDTH, HEIGHT - SQSIZE), LINE_WIDTH)

    def display_winner(self):
            # Blink the winning message
            blink_duration = 3000  # Total blink time in milliseconds
            blink_interval = 500  # Interval between blinks in milliseconds
            num_blinks = blink_duration // (blink_interval * 2)

            font = pygame.font.Font(font_path, font_big)

            if self.winner == 1:
                text = f"{self.player1_name} wins!!!"
                self.player1_score += 1  # Increment Player 1's score
            elif self.winner == 2:
                text = f"{self.player2_name if self.gamemode == 'pvp' else 'AI'} wins!!!"
                self.ai_score += 1  # Increment AI's score
            else:
                text = "It's a tie !!!"

            text_surface = font.render(text, True, PINK_COLOR)
            text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

            # Blink the message
            for _ in range(num_blinks):
                screen.fill(BG_COLOR)
                screen.blit(text_surface, text_rect)
                pygame.display.flip()
                pygame.time.delay(blink_interval)
                screen.fill(BG_COLOR)
                pygame.display.flip()
                pygame.time.delay(blink_interval)

            # Show the final message
            screen.fill(BG_COLOR)
            screen.blit(text_surface, text_rect)

            # Display the scores
            score_font = pygame.font.Font(font_path, font_size)
            score_text = f"{self.player1_name}: {self.player1_score}  |  AI: {self.ai_score}"
            score_surface = score_font.render(score_text, True, PINK_COLOR)
            score_rect = score_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
            screen.blit(score_surface, score_rect)

            pygame.display.flip()
            pygame.time.delay(2000)

    def draw_new_game_button(self):
        # Draws a "New Game" button and returns True if clicked
        return create_button("New Game", WIDTH // 2 - 100, HEIGHT // 2 + 100, 200, 50, RED_COLOR, (150, 200, 200))

    def make_move(self, row, col):
        # Marks the square and toggles turn
        self.board.mark_sqr(row, col, self.player)
        self.draw_fig(row, col)
        self.next_turn()

    def draw_fig(self, row, col, player=None):
        # Calculate the center position for the figure
        center = (col * SQSIZE + SQSIZE // 2, row * SQSIZE + SQSIZE // 2)

        if player is None:
            player = self.player  # Default to the current player

        if player == 1:
            # Draw cross for player 1
            start_desc = (center[0] - RADIUS, center[1] - RADIUS)
            end_desc = (center[0] + RADIUS, center[1] + RADIUS)
            pygame.draw.line(screen, X_COLOR, start_desc, end_desc, CROSS_WIDTH)

            start_asc = (center[0] - RADIUS, center[1] + RADIUS)
            end_asc = (center[0] + RADIUS, center[1] - RADIUS)
            pygame.draw.line(screen, X_COLOR, start_asc, end_asc, CROSS_WIDTH)

        elif player == 2:
            # Draw circle for player 2
            pygame.draw.circle(screen, O_COLOR, center, RADIUS, CIRC_WIDTH)

    def next_turn(self):
        # Switches to the next player
        self.player = self.player % 2 + 1

    def isover(self):
        # Checks if the game is over
        result = self.board.final_state(self, show=True)  # Pass self as the Game instance
        if result != 0:
            self.winner = result
            return True
        elif self.board.isfull():
            self.winner = None
            return True
        return False

    def reset(self):
        """Resets the game board but retains scores."""
        self.board = Board()  # Reset the board
        self.player = 1       # Start with player 1
        self.running = True   # Activate the game
        self.winner = None    # Clear the winner
        screen.fill(BG_COLOR)
        self.show_lines()
        pygame.display.update()

def main():
    """Main function that runs the game loop and handles game flow."""
    running = True
    while running:
        # Start with mode selection to get the game mode (PvP or PvE)
        game_mode = mode_selection()
        
        # Initialize game settings with player names and AI difficulty if needed
        game_mode, level, player1_name, player2_name = initialize_game(game_mode)
        
        # Initialize Game instance with the selected settings
        game_instance = Game(player1_name, player2_name)
        game_instance.gamemode = game_mode
        game_instance.ai = AI(difficulty=level)  # Assign AI if needed
        board = game_instance.board  # Reference the game board
        ai = game_instance.ai        # Reference the AI instance
        game_over = False            # Flag to track game over status

        # In-game loop
        in_game = True
        while in_game:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    # Handle game mode changes or game resets
                    if event.key == pygame.K_g:  # Change game mode
                        game_instance.change_gamemode()
                    if event.key == pygame.K_r:  # Reset game
                        game_instance.reset()
                        board = game_instance.board
                        ai = game_instance.ai
                        game_instance.gamemode = game_mode

                    # Adjust AI difficulty (optional shortcut keys)
                    if event.key == pygame.K_0:  # Easy
                        ai.level = 0
                    if event.key == pygame.K_1:  # Medium
                        ai.level = 1
                    if event.key == pygame.K_2:  # Hard
                        ai.level = 2

                if event.type == pygame.MOUSEBUTTONDOWN and game_instance.running:
                    # Handle player moves
                    pos = event.pos
                    row = pos[1] // SQSIZE
                    col = pos[0] // SQSIZE
                    if board.empty_sqr(row, col):
                        game_instance.make_move(row, col)
                        if game_instance.isover():  # Check if the game is over
                            game_instance.running = False
                            game_over = True 

            # AI's turn
            if game_instance.gamemode == 'ai' and game_instance.player == ai.player and game_instance.running:
                pygame.display.update()
                row, col = ai.eval(board)  # AI evaluates the board for the next move
                game_instance.make_move(row, col)
                if game_instance.isover():
                    game_instance.running = False
                    game_over = True

            # Handle game over and post-game screen
            if game_over:
                game_instance.display_winner()  # Display the winner
                pygame.display.update()
                pygame.time.delay(3000)

                # Post-game options: Main Menu, Restart, Exit
                choice = post_game_screen()

                if choice == "main_menu":
                    pygame.time.wait(1500) 
                    game_mode = mode_selection()
                    in_game = False
                    
                elif choice == "restart":
                    # Restart the game with the same settings
                    game_instance.reset()
                    board = game_instance.board
                    ai = game_instance.ai
                    game_over = False  # Reset game_over flag
                elif choice == "exit":
                    pygame.quit()
                    sys.exit()

            # Update the display
            pygame.display.update()


main()
