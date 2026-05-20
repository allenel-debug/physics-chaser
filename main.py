import pygame

# Initialize Pygame systems
pygame.init()

# Use SCALED to automatically fit large virtual resolutions to any monitor size
VIRTUAL_RES = (4000, 2000)
screen = pygame.display.set_mode(VIRTUAL_RES, pygame.SCALED)
pygame.display.set_caption("Physics Chaser")
clock = pygame.time.Clock()

# Player square setup (Using floats for position to ensure silky-smooth movement tracking)
square_rect = pygame.FRect(2950, 1920, 50, 50)
PLAYER_SPEED = 1200  # Pixels per second

# Chasing circle setup
circle_pos = pygame.Vector2(1500, 1500)
circle_spd = pygame.Vector2(0, 0)
circle_rad = 20

# Delta-time balanced physics constants
CIRCLE_ACC = 0.6       # Base acceleration strength
CIRCLE_DRAG = 0.9      # Friction factor applied per second
BOUNCE_STR = 1.0       # Perfect elasticity ratio (1.0 = no energy lost)

running = True
while running:
    # Safely unpack frame delta-time in seconds (capped to prevent massive physics jumps on lag)
    dt = min(clock.tick(60) / 1000.0, 0.1)
    
    # Process Window Close Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. Framerate-Independent Player Input Tracker
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:    square_rect.y -= PLAYER_SPEED * dt
    if keys[pygame.K_DOWN]:  square_rect.y += PLAYER_SPEED * dt
    if keys[pygame.K_LEFT]:  square_rect.x -= PLAYER_SPEED * dt
    if keys[pygame.K_RIGHT]: square_rect.x += PLAYER_SPEED * dt
    
    # 2. Advanced Dynamic Chasing Loop
    # Apply friction using delta-time power-scaling to keep friction feeling native across variable framerates
    circle_spd *= (CIRCLE_DRAG ** dt)
    
    # Track target distance vectors 
    target_pos = pygame.Vector2(square_rect.center)
    direction_vector = target_pos - circle_pos
    
    # Accelerate toward the player square
    circle_spd += direction_vector * CIRCLE_ACC * dt
    circle_pos += circle_spd

    # 3. Independent X/Y Corner-Aware Collision Handlers
    # Horizontal Checks (Left and Right Walls)
    if circle_pos.x < circle_rad:
        circle_pos.x = circle_rad
        circle_spd.x = -circle_spd.x * BOUNCE_STR
    elif circle_pos.x > VIRTUAL_RES[0] - circle_rad:
        circle_pos.x = VIRTUAL_RES[0] - circle_rad
        circle_spd.x = -circle_spd.x * BOUNCE_STR

    # Vertical Checks (Top and Bottom Walls)
    if circle_pos.y < circle_rad:
        circle_pos.y = circle_rad
        circle_spd.y = -circle_spd.y * BOUNCE_STR
    elif circle_pos.y > VIRTUAL_RES[1] - circle_rad:
        circle_pos.y = VIRTUAL_RES[1] - circle_rad
        circle_spd.y = -circle_spd.y * BOUNCE_STR

    # 4. Rendering Pipe
    screen.fill("black")
    pygame.draw.rect(screen, "red", square_rect)
    pygame.draw.circle(screen, "white", circle_pos, circle_rad)
    
    pygame.display.flip()

pygame.quit()
