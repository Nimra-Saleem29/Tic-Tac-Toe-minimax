class Minimax:
    def __init__(self, game_state):
        self.game_state = game_state

    def is_terminal(self, state):
        return self.check_winner(state) or ' ' not in state

    def utility(self, state):
        winner = self.check_winner(state)
        if winner == 'X':
            return -1
        elif winner == 'O':
            return 1
        return 0

    def heuristic(self, state):
        score = 0
        for condition in [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]:
            values = [state[i] for i in condition]
            if values.count('O') == 2 and values.count(' ') == 1:
                score += 10
            elif values.count('X') == 2 and values.count(' ') == 1:
                score -= 10
        return score

    def minimax(self, state, depth, maximizing_player):
        if self.is_terminal(state):
            return self.utility(state)
        if depth == 0:
            return self.heuristic(state)

        if maximizing_player:
            max_eval = float('-inf')
            for move in self.available_moves(state):
                state[move] = 'O'
                eval = self.minimax(state, depth - 1, False)
                state[move] = ' '
                max_eval = max(max_eval, eval)
            return max_eval
        else:
            min_eval = float('inf')
            for move in self.available_moves(state):
                state[move] = 'X'
                eval = self.minimax(state, depth - 1, True)
                state[move] = ' '
                min_eval = min(min_eval, eval)
            return min_eval

    def best_move(self, state):
        best_val = float('-inf')
        move = -1
        for m in self.available_moves(state):
            state[m] = 'O'
            move_val = self.minimax(state, 3, False)
            state[m] = ' '
            if move_val > best_val:
                best_val = move_val
                move = m
        return move

    def available_moves(self, state):
        return [i for i in range(len(state)) if state[i] == ' ']

    def check_winner(self, state):
        win_conditions = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
        for condition in win_conditions:
            if state[condition[0]] == state[condition[1]] == state[condition[2]] and state[condition[0]] != ' ':
                return state[condition[0]]
        return None


def main():
    board = [' ' for _ in range(9)]
    human_player = 'X'
    ai_player = 'O'
    current_player = human_player

    ai = Minimax(board)

    while ' ' in board:
        print_board(board)

        if current_player == human_player:
            move = int(input("Enter your move (0-8): "))
            if board[move] == ' ':
                board[move] = human_player
                if ai.check_winner(board):
                    print_board(board)
                    print("You win!")
                    return
                current_player = ai_player
            else:
                print("Invalid move, try again.")
        else:
            move = ai.best_move(board)
            board[move] = ai_player
            print(f"AI selects position {move}")
            if ai.check_winner(board):
                print_board(board)
                print("AI wins!")
                return
            current_player = human_player

    print_board(board)
    print("Game ended in a draw!")


def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}\n---------\n{board[3]} | {board[4]} | {board[5]}\n---------\n{board[6]} | {board[7]} | {board[8]}")

main()

