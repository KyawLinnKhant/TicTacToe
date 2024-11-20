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

# --- PYGAME SETUP ---

pygame.init()
screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
pygame.display.set_caption('TIC TAC TOE AI')
screen.fill( BG_COLOR )

def welcome_screen():
    player_name = ""

    while True:
        screen.fill(BG_COLOR)

        # Title with JJK font styling
        font = pygame.font.Font(None, 80)
        text = font.render("KLK's TIC TAC TOE", True, (255, 255, 255))
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 4))

        # Input box (lowered position)
        input_box = pygame.Rect(WIDTH // 4, HEIGHT // 2 + 50, WIDTH // 2, 60)
        pygame.draw.rect(screen, (0, 0, 0), input_box)  # Black box for JJK theme
        font = pygame.font.Font(None, 40)
        input_text = font.render(player_name or "Enter your name...", True, (255, 255, 255))
        screen.blit(input_text, (input_box.x + 10, input_box.y + 15))

        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return player_name.strip() or "Player 1"  # Proceed with Enter
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                else:
                    player_name += event.unicode

            if event.type == pygame.MOUSEBUTTONDOWN and input_box.collidepoint(event.pos):
                return player_name.strip() or "Player 1"  # Proceed with mouse click


def choose_markers():
    while True:
        screen.fill(BG_COLOR)

        # Title
        font = pygame.font.Font(None, 80)
        text = font.render("Choose Markers", True, (255, 255, 255))
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 4))

        # Buttons
        x_button = pygame.Rect(WIDTH // 4 - 75, HEIGHT // 2, 150, 80)
        o_button = pygame.Rect(WIDTH * 3 // 4 - 75, HEIGHT // 2, 150, 80)

        pygame.draw.rect(screen, CROSS_COLOR, x_button)
        pygame.draw.rect(screen, CIRC_COLOR, o_button)

        # X and O text
        x_text = font.render("X", True, (255, 255, 255))
        o_text = font.render("O", True, (0, 0, 0))

        screen.blit(x_text, (x_button.x + x_button.width // 2 - x_text.get_width() // 2, x_button.y + 20))
        screen.blit(o_text, (o_button.x + o_button.width // 2 - o_text.get_width() // 2, o_button.y + 20))

        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if x_button.collidepoint(event.pos):  # Player clicked X button
                    return 1  # X chosen
                if o_button.collidepoint(event.pos):  # Player clicked O button
                    return 2  # O chosen

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:  # Player pressed X key
                    return 1  # X chosen
                if event.key == pygame.K_o:  # Player pressed O key
                    return 2  # O chosen

def select_difficulty_updated():
    slider_value = 0
    dragging = False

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

        # Title
        font = pygame.font.Font(None, 60)
        text = font.render("Select Difficulty", True, (255, 255, 255))
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 4))

        # Slider
        slider_rect = pygame.Rect(WIDTH // 4, HEIGHT // 2, WIDTH // 2, 10)
        pygame.draw.rect(screen, LINE_COLOR, slider_rect)

        # Knob
        knob_x = slider_rect.x + int((slider_value / 100) * slider_rect.width) - 10
        knob_rect = pygame.Rect(knob_x, slider_rect.y - 10, 20, 30)
        pygame.draw.rect(screen, (87, 86, 102), knob_rect)  # Darker knob

        # Sims-like Markers with Snap Points
        marker_font = pygame.font.Font(None, 30)
        for percent in snap_points:  # Add markers at 0%, 25%, 50%, 75%, and 100%
            marker_x = slider_rect.x + int((percent / 100) * slider_rect.width)

            # Draw Sims-like crystal markers
            pygame.draw.polygon(
                screen,
                (0, 255, 0),  # Green for the Sims crystals
                [
                    (marker_x, slider_rect.y - 25),  # Top point
                    (marker_x - 10, slider_rect.y - 10),  # Bottom-left
                    (marker_x, slider_rect.y),  # Middle-bottom
                    (marker_x + 10, slider_rect.y - 10),  # Bottom-right
                ]
            )

            # Draw percentage labels below markers
            percent_text = marker_font.render(f"{percent}%", True, (255, 255, 255))
            screen.blit(percent_text, (marker_x - percent_text.get_width() // 2, slider_rect.y + 30))

        # Confirm Button
        confirm_button = pygame.Rect(WIDTH // 2 - 75, HEIGHT * 3 // 4, 150, 50)
        pygame.draw.rect(screen, (187, 61, 56), confirm_button)
        confirm_text = font.render("Confirm", True, (255, 255, 255))
        screen.blit(confirm_text, (confirm_button.x + confirm_button.width // 2 - confirm_text.get_width() // 2, confirm_button.y + 10))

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


def post_game_screen_updated(winner, scores, player_name, player_marker):
    while True:
        screen.fill(BG_COLOR)

        # Title
        font = pygame.font.Font(None, 60)
        if winner == player_marker:
            text = font.render(f"{player_name} Wins!", True, (255, 255, 255))
        elif winner == (2 if player_marker == 1 else 1):  # AI wins
            text = font.render("AI Wins!", True, (255, 255, 255))
        else:
            text = font.render("It's a Draw!", True, (255, 255, 255))
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 6))

        # Scores
        score_font = pygame.font.Font(None, 40)
        score_text = score_font.render(f"{player_name}: {scores['Player']} | Draw: {scores['Draw']} | AI: {scores['AI']}", True, (255, 255, 255))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 3))

        # Buttons with spacing
        button_width = 150
        button_height = 80
        button_spacing = 50  # Add gap between buttons

        menu_button = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2, button_width, button_height)  # Shifted left
        restart_button = pygame.Rect(WIDTH // 2 - button_width // 2, HEIGHT // 2, button_width, button_height)  # Centered
        exit_button = pygame.Rect(WIDTH // 2 + 100, HEIGHT // 2, button_width, button_height)  # Shifted right

        pygame.draw.rect(screen, (87, 86, 102), menu_button)  # Gray for Menu
        pygame.draw.rect(screen, (187, 61, 56), restart_button)  # Deep red for Restart
        pygame.draw.rect(screen, (50, 50, 50), exit_button)  # Black for Exit

        menu_text = font.render("Menu", True, (255, 255, 255))
        restart_text = font.render("Restart", True, (255, 255, 255))
        exit_text = font.render("Exit", True, (255, 255, 255))

        screen.blit(menu_text, (menu_button.x + menu_button.width // 2 - menu_text.get_width() // 2, menu_button.y + 20))
        screen.blit(restart_text, (restart_button.x + restart_button.width // 2 - restart_text.get_width() // 2, restart_button.y + 20))
        screen.blit(exit_text, (exit_button.x + exit_button.width // 2 - exit_text.get_width() // 2, exit_button.y + 20))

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
                    color = CIRC_COLOR if self.squares[0][col] == 2 else CROSS_COLOR
                    iPos = (col * SQSIZE + SQSIZE // 2, 20)
                    fPos = (col * SQSIZE + SQSIZE // 2, HEIGHT - 20)
                    pygame.draw.line(screen, color, iPos, fPos, LINE_WIDTH)
                return self.squares[0][col]

        # horizontal wins
        for row in range(ROWS):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                if show:
                    color = CIRC_COLOR if self.squares[row][0] == 2 else CROSS_COLOR
                    iPos = (20, row * SQSIZE + SQSIZE // 2)
                    fPos = (WIDTH - 20, row * SQSIZE + SQSIZE // 2)
                    pygame.draw.line(screen, color, iPos, fPos, LINE_WIDTH)
                return self.squares[row][0]

        # desc diagonal (top-left to bottom-right)
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            if show:
                color = CIRC_COLOR if self.squares[1][1] == 2 else CROSS_COLOR
                iPos = (20, 20)
                fPos = (WIDTH - 20, HEIGHT - 20)
                pygame.draw.line(screen, color, iPos, fPos, LINE_WIDTH)
            return self.squares[1][1]

        # asc diagonal (bottom-left to top-right)
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            if show:
                color = CIRC_COLOR if self.squares[1][1] == 2 else CROSS_COLOR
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
            level (int): Probability (0-100) of using the minimax algorithm.
            player (int): The symbol assigned to the AI (1 for X, 2 for O).
        """
        self.level = level  # Difficulty level as a percentage
        self.player = player  # AI's assigned symbol (X or O)

    # --- RANDOM MOVE ---
    def rnd(self, board):
        """
        Chooses a random move from available empty squares.
        Args:
            board (Board): The current game board.
        Returns:
            tuple: A random (row, col) move.
        """
        empty_sqrs = board.get_empty_sqrs()
        idx = random.randrange(0, len(empty_sqrs))
        return empty_sqrs[idx]  # (row, col)

    # --- MINIMAX ALGORITHM ---
    def minimax(self, board, maximizing):
        """
        Implements the minimax algorithm for optimal AI decision-making.
        Args:
            board (Board): The current game board.
            maximizing (bool): Whether the current turn is maximizing (AI's turn).
        Returns:
            tuple: (evaluation score, best move (row, col)).
        """
        # Terminal state evaluation
        case = board.final_state()
        if case == 1:  # Player 1 (AI) wins
            return 1, None
        if case == 2:  # Player 2 (Human) wins
            return -1, None
        if board.isfull():  # Draw
            return 0, None

        # Recursive minimax logic
        if maximizing:
            max_eval = -float('inf')
            best_move = None
            for (row, col) in board.get_empty_sqrs():
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, 1)  # AI move
                eval = self.minimax(temp_board, False)[0]
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row, col)
            return max_eval, best_move
        else:
            min_eval = float('inf')
            best_move = None
            for (row, col) in board.get_empty_sqrs():
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, 2)  # Human move
                eval = self.minimax(temp_board, True)[0]
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row, col)
            return min_eval, best_move

    # --- EVALUATE MOVE ---
    def eval(self, main_board):
        """
        Evaluates the AI's next move based on the difficulty level.
        Args:
            main_board (Board): The current game board.
        Returns:
            tuple: The chosen move (row, col).
        """
        if random.randint(0, 100) < self.level:
            # Use minimax with a probability proportional to the difficulty level
            if main_board.isempty():
                move = (1, 1)  # Prioritize center for the first move
                print("AI chooses center for its first move.")
            else:
                _, move = self.minimax(main_board, False)
        else:
            # Use random move otherwise
            move = self.rnd(main_board)

        print(f"AI has chosen to mark the square at {move} with difficulty level {self.level}")
        return move  # (row, col)


    # --- MAIN EVAL ---

    def eval(self, main_board):
        if self.level == 0:
            # Random choice for easy difficulty
            eval = 'random'
            move = self.rnd(main_board)
        else:
            # Optimal choice using minimax algorithm
            if main_board.isempty():
                # AI's first move: prioritize center square if board is empty
                move = (1, 1)  # Center
                print("AI chooses center for its first move.")
            else:
                # Use minimax for subsequent moves
                eval, move = self.minimax(main_board, False)

        print(f'AI has chosen to mark the square in pos {move}')
        return move  # (row, col)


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
        # bg
        screen.fill(BG_COLOR)

        # vertical
        pygame.draw.line(screen, LINE_COLOR, (SQSIZE, 0), (SQSIZE, HEIGHT), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (WIDTH - SQSIZE, 0), (WIDTH - SQSIZE, HEIGHT), LINE_WIDTH)

        # horizontal
        pygame.draw.line(screen, LINE_COLOR, (0, SQSIZE), (WIDTH, SQSIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT - SQSIZE), (WIDTH, HEIGHT - SQSIZE), LINE_WIDTH)

    def draw_fig(self, row, col):
        if self.player == 1:
            # Draw cross
            start_desc = (col * SQSIZE + OFFSET, row * SQSIZE + OFFSET)
            end_desc = (col * SQSIZE + SQSIZE - OFFSET, row * SQSIZE + SQSIZE - OFFSET)
            pygame.draw.line(screen, CROSS_COLOR, start_desc, end_desc, CROSS_WIDTH)
            start_asc = (col * SQSIZE + OFFSET, row * SQSIZE + SQSIZE - OFFSET)
            end_asc = (col * SQSIZE + SQSIZE - OFFSET, row * SQSIZE + OFFSET)
            pygame.draw.line(screen, CROSS_COLOR, start_asc, end_asc, CROSS_WIDTH)

        elif self.player == 2:
            # Draw circle
            center = (col * SQSIZE + SQSIZE // 2, row * SQSIZE + SQSIZE // 2)
            pygame.draw.circle(screen, CIRC_COLOR, center, RADIUS, CIRC_WIDTH)

    # --- OTHER METHODS ---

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
            1 if Player 1 (X) wins,
            2 if Player 2 (O) wins,
            0 for a draw.
        """
        final_state = self.board.final_state()
        return final_state  # 1 for Player 1, 2 for Player 2, 0 for no winner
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
    difficulty = select_difficulty_updated()  # Use the updated function

    while True:
        game = Game(player_name, player_marker, difficulty)  # Pass arguments to Game
        game.play()

        # Get the winner after the game ends
        winner = game.get_winner()

        # Update scores
        if winner == player_marker:
            scores["Player"] += 1
        elif winner == 2 if player_marker == 1 else 1:
            scores["AI"] += 1
        else:
            scores["Draw"] += 1

        # Show the post-game screen with scores
        post_game_action = post_game_screen_updated(winner, scores, player_name, player_marker)
        if post_game_action == "menu":
            main()  # Restart the main menu
        elif post_game_action == "restart":
            continue  # Restart the game
        elif post_game_action == "exit":
            break

main()
