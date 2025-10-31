
from constants import *

class MoveHistory:
    
    def __init__(self):
        self.moves = []
        
    def add_move(self, move_notation, color):
        self.moves.append((move_notation, color))
        
    def get_move_count(self):
        return len(self.moves)
        
    def get_last_move(self):
        if self.moves:
            return self.moves[-1]
        return None
        
    def clear(self):
        self.moves = []
        
    def get_moves_for_color(self, color):
        return [move for move, move_color in self.moves if move_color == color]
        
    def get_move_pair(self, move_number):
        white_move = None
        black_move = None
        
        for i, (move, color) in enumerate(self.moves):
            if color == WHITE and i // 2 + 1 == move_number:
                white_move = move
            elif color == BLACK and i // 2 + 1 == move_number:
                black_move = move
                
        return white_move, black_move
        
    def export_pgn(self):
        pgn_moves = []
        move_number = 1
        
        for i in range(0, len(self.moves), 2):
            white_move = self.moves[i][0] if i < len(self.moves) else ""
            black_move = self.moves[i + 1][0] if i + 1 < len(self.moves) else ""
            
            if white_move and black_move:
                pgn_moves.append(f"{move_number}. {white_move} {black_move}")
            elif white_move:
                pgn_moves.append(f"{move_number}. {white_move}")
                
            move_number += 1
            
        return " ".join(pgn_moves)
        
    def is_empty(self):
        return len(self.moves) == 0
