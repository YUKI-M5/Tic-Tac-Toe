class Game:
    
    def __init__(self):
            self.score = {
            'Player1': 0,
            'Player2': 0
        }
        
    def setup(self):
        self.board = [
            [' ', ' ', ' '],
            [' ', ' ', ' '],
            [' ', ' ', ' ']
        ]
        self.turn_player1 = True
        self.is_game_over = False
        
    def display_state(self):
        print()
        for i in range(3):
            row = ' | '.join(self.board[i])
            print(row)
            if i < 2:
                print('-'*9)
                
    def check_turn(self):
        if self.turn_player1:
            print("Player1's Turn")
        else:
            print("Player2's Turn")
            
                
    def get_position(self):
        while True:
            self.get_row = int(input("Enter row position: "))
            self.get_column = int(input("Enter column position: "))
            if self.get_row > 2 or self.get_column > 2 or self.get_column < 0 or self.get_row < 0:
                print("position out of range!!")
            elif self.board[self.get_row][self.get_column] == "X" or self.board[self.get_row][self.get_column] == "O":
                    print('Cell alredy occupied!!')
            else:
                break
                
        
    def update_state(self):
        if self.turn_player1:
            self.board[self.get_row][self.get_column] = "X"
            self.turn_player1 = False
        else:
            self.board[self.get_row][self.get_column] = "O"
            self.turn_player1 = True
            
    def check_win(self):
        win = 0
        draw = 0
        for i in self.board:
            if i[0] == i[1] == i[2] and ' ' not in i:
                if "X" in i:
                    win = 1
                else:
                    win = 2 
        for i in range(3):
            coln = [self.board[j][i] for j in range(3)]
            if coln[0] == coln[1] == coln[2] and ' ' not in coln:
                if "X" in coln:
                    win = 1
                else:
                    win = 2
        diag1 = [self.board[i][i] for i in range(3)]
        if diag1[0] == diag1[1] == diag1[2] and ' ' not in diag1:
            if "X" in diag1:
                win = 1
            else:
                win = 2
        diag2 = [self.board[i][2-i] for i in range(3)]
        if diag2[0] == diag2[1] == diag2[2] and ' ' not in diag2:
            if "X" in diag2:
                win = 1
            else:
                win = 2
        if any(' ' in row for row in self.board):
            draw = 0
        else:
            draw = 1
        if win == 1:
            print("Player1 WIN!!")
            self.score['Player1'] += 1
            self.is_game_over = True
        elif win == 2:
            print("Player2 WIN!!")
            self.score['Player2'] += 1
            self.is_game_over = True
        elif (win != 1 or win != 2) and draw == 1:
            print("It's a Draw!!")
            self.is_game_over = True
            
    def run(self):
        self.setup()
        while not self.is_game_over:
            self.display_state()
            self.check_turn()
            self.get_position()
            self.update_state()
            self.check_win()
        self.display_state()
        
    def play(self):
        print("Welcome To Tic-Tac-Toe!")
        print()
        while True:
            self.run()
            print()
            again = input('Play Again? (y/n)')
            if again.lower() != "y":
                break
        print()
        print("Score:")
        for i, j in self.score.items():
            print(f'{i}: {j}')
        
game = Game()
game.play()