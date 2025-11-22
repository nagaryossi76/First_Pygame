import pygame

# Initialize Pygame
pygame.init()
# Set up the drawing window
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Simple Pygame")
   # Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Main function
def main():
    
    # Rectangle setup
    square_width = 100
    square_height = 25
    


    # Number of rectangles to draw
    rows = 6       
    cols = 8
    rect_width=80 
    rect_height=25
    start_x = 50  # Starting x position for grid
    start_y = 50  # Starting y position for grid
    gap_x = 10    # Horizontal gap between rectangles
    gap_y = 10    # Vertical gap between rectangles

    
    # Start position (centered horizontally, 50px from bottom)
    x = (screen_width - square_width) // 2
    y = screen_height - 50

    # Ball setup
    ball_radius = 7
    ball_x, ball_y = screen_width/2, 100
    ball_dx, ball_dy = 0.1, 0.1   # Ball movement speed

    # Movement speed
    speed = 0.5

    # Run until the user asks to quit
    running = True
    while running:
        # Fill background
        screen.fill(WHITE)
        # Draw multiple rectangles using the function
        draw_rect_grid(screen, rows, cols, rect_width, rect_height, start_x, start_y, gap_x, gap_y)
       
        # Draw rectangle
        pygame.draw.rect(screen, RED, (x, y, square_width, square_height))
        pygame.draw.circle(screen, BLUE, (int(ball_x), int(ball_y)), ball_radius)
        # Update display
        pygame.display.flip()
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        # Keyboard input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            x -= speed
        if keys[pygame.K_RIGHT]:
            x += speed
        # Prevent going out of bounds
        if x < 0:
            x = 0
        if x > screen_width - square_width:
            x = screen_width - square_width
        # Update ball position
        ball_x += ball_dx
        ball_y += ball_dy
        # Check for collision with rectangle
        if (x < ball_x < x + square_width) and (y < ball_y + ball_radius < y + square_height):
            ball_dy = -ball_dy   # Reverse ball direction
        # Bounce off walls
        if ball_x <= ball_radius or ball_x >= screen_width - ball_radius:
            ball_dx = -ball_dx
        if ball_y <= ball_radius or ball_y >= screen_height - ball_radius:
            ball_dy = -ball_dy  

    # Quit Pygame
    pygame.quit()

def draw_rect_grid(screen, rows, cols, rect_width, rect_height, start_x, start_y, gap_x, gap_y):
    """
    מציירת מערך דו-ממדי של מלבנים.
    :param rows: מספר שורות
    :param cols: מספר עמודות
    :param rect_width: רוחב מלבן
    :param rect_height: גובה מלבן
    :param start_x: נקודת התחלה בציר X
    :param start_y: נקודת התחלה בציר Y
    :param gap_x: רווח אופקי בין מלבנים
    :param gap_y: רווח אנכי בין מלבנים
    """
    for row in range(rows):
        for col in range(cols):
            x = start_x + col * (rect_width + gap_x)
            y = start_y + row * (rect_height + gap_y)
            pygame.draw.rect(screen, RED, (x, y, rect_width, rect_height))

# Run the game
if __name__ == "__main__":
    main()
