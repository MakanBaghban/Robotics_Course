# %% Libraries

import pygame
import sys
import random
import time
import serial
import numpy as np

# %% Initialize Pygame

pygame.init()

# %% Constants

WIDTH, HEIGHT = 600, 600
CELL_SIZE = 30
ROWS, COLS = HEIGHT // CELL_SIZE, WIDTH // CELL_SIZE
FPS = 200  # Adjust the FPS for slower movement
threshold = 25  #degree
isMoved = False

# %% Colors

WHITE = (255, 255, 255)
GRAY = (181, 176, 173)
DARK_BLUE = (3, 102, 150)
MEDIUM_BLUE = (7, 87, 91)
LIGHT_BLUE = (173, 216, 230)
RED = (255, 0, 0)

# %% Initialize clock

clock = pygame.time.Clock()

# %% Initialize serial communication with Arduino

# Connect the python to the serial port.
arduino_data = serial.Serial('com3', 250000)
time.sleep(1)

toRad = np.pi/180.0
toDeg = 1/toRad


# %% Maze generation 

def generate_maze():
    maze = [[0] * COLS for _ in range(ROWS)]
    stack = []
    start_cell = (1, 1)
    end_cell = (ROWS - 3, COLS - 3)
    stack.append(start_cell)
    maze[start_cell[0]][start_cell[1]] = 1

    while stack:
        current_cell = stack[-1]
        neighbors = [
            (current_cell[0] - 2, current_cell[1]),
            (current_cell[0] + 2, current_cell[1]),
            (current_cell[0], current_cell[1] - 2),
            (current_cell[0], current_cell[1] + 2),
        ]
        unvisited_neighbors = [neighbor for neighbor in neighbors if 0 < neighbor[0] < ROWS - 1 and 0 < neighbor[1] < COLS - 1 and maze[neighbor[0]][neighbor[1]] == 0]

        if unvisited_neighbors:
            chosen_neighbor = random.choice(unvisited_neighbors)
            maze[chosen_neighbor[0]][chosen_neighbor[1]] = 1
            maze[(chosen_neighbor[0] + current_cell[0]) // 2][(chosen_neighbor[1] + current_cell[1]) // 2] = 1
            stack.append(chosen_neighbor)
        else:
            stack.pop()

    return maze, start_cell, end_cell

maze, start_point, end_point = generate_maze()

# Player position
player_row, player_col = start_point
# %% Movement State

def move_state(pitch, yaw):
    output =" "
    if(pitch > threshold):
        output ="UP"
    elif(pitch < -threshold):
        output ="DOWN"    
    elif(yaw > threshold):
        output ="RIGHT"
    elif(yaw < -threshold):
        output ="LEFT"    

    return output

# %% Check Threshold

def check_threshold(pitch , yaw):
    output = False
    
    if (pitch >= threshold) or (yaw >= threshold) or (pitch <= -threshold) or (yaw <= -threshold):
        output = True
    else:
        output = False
    
    return output

# %% Game

# Initialize the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Game")

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
    
    # Read data from MPU-6050 sensor through serial communication
    
    while arduino_data.inWaiting() == 0:
        pass
    data_packet = arduino_data.readline()
    try:
        data_packet = str(data_packet, 'utf-8')
        split_packet = data_packet.split(" ")
        pitch = float(split_packet[1])
        yaw = float(split_packet[2])
        
        
        # Adjust player position based on MPU-6050 data
        
        threshold_state = check_threshold(pitch , yaw)        
        if(threshold_state):
            if(isMoved == False):                
                state = move_state(pitch , yaw);
                if (state == "LEFT") and player_col > 0 and maze[player_row][player_col - 1] == 1:
                    player_col -= 1
                if (state == "RIGHT") and player_col < COLS - 1 and maze[player_row][player_col + 1] == 1:
                    player_col += 1
                if (state == "UP") and player_row > 0 and maze[player_row - 1][player_col] == 1:
                    player_row -= 1
                if (state == "DOWN") and player_row < ROWS - 1 and maze[player_row + 1][player_col] == 1:
                    player_row += 1 
                    
                isMoved = True
        else:
            isMoved = False
            
        # Draw maze
        screen.fill(WHITE)
        for row in range(ROWS):
            for col in range(COLS):
                if maze[row][col] == 1:
                    pygame.draw.rect(screen, MEDIUM_BLUE, (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        for row in range(ROWS):
            for col in range(COLS):
                if (row, col) == start_point:
                    pygame.draw.rect(screen, LIGHT_BLUE, (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE))
                elif (row, col) == end_point:
                    pygame.draw.rect(screen, LIGHT_BLUE, (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    
        # Draw player
        pygame.draw.circle(screen, GRAY, (player_col * CELL_SIZE + CELL_SIZE // 2, player_row * CELL_SIZE + CELL_SIZE // 2), CELL_SIZE // 3)
        
        # Check if the player reaches the end point
        if (player_row, player_col) == end_point:
            pygame.display.flip()
            print("Congratulations! You reached the end of the maze.")
            time.sleep(5)
            pygame.quit()
            sys.exit()
        pygame.display.flip()
        clock.tick(FPS)
        
    except:
        pass
    
    
