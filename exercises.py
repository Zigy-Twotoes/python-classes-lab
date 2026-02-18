class Game():
    def __init__(self, turn='x', tie=False, winner=None):
        self.turn = turn
        self.winner = winner
        self.tie = tie
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
    def play_game(self): 
        return "Welcome to tic-tac-toe"
    def print_board(self):
        b = self.board
        print(f"""
              A   B   C
          1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
              ----------
          2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
              ----------
          3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)
    def print_message(self):
        if self.tie == True:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")
    def get_move(self):
            move = input(f"Enter a valid move (example: A1): ").lower()
            for val in self.board:
                if val == move and self.board[val] is None:
                    self.board[move] = self.turn
                    break
                else:
                    print("Invald input. Please choose an epmty     square")
    def check_for_winner(self):
        win_conditions = [
            ['a1', 'b1', 'c1'],
            ['a2', 'b2', 'c2'],
            ['a3', 'b3', 'c3'],
            ['a1', 'a2', 'a3'],
            ['b1', 'b2', 'b3'],
            ['c1', 'c2', 'c3'],
            ['a1', 'b2', 'c3'],
            ['c1', 'b2', 'a3']
        ]
        for win in win_conditions:
            if (self.board[win[0]] == self.board[win[1]] == self.board[win[2]]) and self.board[win[0]] is not None and self.winner == None:
                self.winner = self.board[win[0]]
    def check_for_tie(self):
        if None not in self.board.values():
            self.tie = True      
    def switch_turn(self):
        if self.turn == 'x':
            self.turn = 'o'
            print(f"Its player {self.turn}'s turn!")
        else:
            self.turn = 'x'
            print(f"Its player {self.turn}'s turn!")
    def render(self):
        self.print_board()
        self.print_message()
    def play_game(self):
        print("Lets Play Tic-Tac-Toe")
        while self.winner == None and self.tie == False:
            self.render()
            self.get_move()
            self.check_for_winner()
            self.check_for_tie()
            self.switch_turn()
        self.render()
            

            
        
    

game_instance = Game()
game_instance.play_game()


