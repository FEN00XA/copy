
import sys
import pygame

from game import ChessGame


def main():
    
    pygame.init()
    #print(" Pygame initialized")
    
    game = ChessGame()
    #print(" Chess game initialized")
    
    clock = pygame.time.Clock()
    running = True
    #print(" Starting game loop...")
    
    #print(" Game window should now be visible!")
    #print(" Click and drag pieces to move them")
    #print(" Press 'R' twice to reset the game")
    #print(" Close the window to exit")
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                #print(" Game window closed by user")
                running = False
            else:
                game.handle_event(event)
        
        game.update()
        game.draw()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
