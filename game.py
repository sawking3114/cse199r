import pygame

pygame.init()
screen = pygame.display.set_mode((1000, 800))
clock = pygame.time.Clock()
running = True
player_pos = pygame.Vector2(400, 300)
dt = 0
grid_width = 800
grid_height = 600
cell_size = 50
grid_color = (200, 200, 200)

def draw_grid(screen):
    for x in range(0, grid_width + 1, cell_size):
        pygame.draw.line(screen, grid_color, (x, 0), (x, grid_height))
    for y in range(0, grid_height + 1, cell_size):
        pygame.draw.line(screen, grid_color, (0, y), (grid_width, y))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((70, 70, 200)) # Clear screen
    pygame.draw.circle(screen, "red", player_pos, 40)
    draw_grid(screen)
    pygame.display.flip() # Update display
    clock.tick(60) # Limit FPS

pygame.quit()
