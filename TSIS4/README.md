# TSIS4 - Advanced Snake Game

## Project Description
This project is an advanced Snake Game developed using Python and Pygame.

The game includes additional features such as poison food, power-ups, levels, and database integration.

## Features
- Snake movement using arrow keys
- Normal food and score system
- Poison Food that reduces snake length
- Speed Boost power-up
- Slow Motion power-up
- Shield power-up
- Multiple game levels
- Game Over and Retry
- Player registration and login
- Personal Best score
- Leaderboard
- PostgreSQL database integration

## Technologies
- Python
- Pygame
- PostgreSQL
- Psycopg2

## Project Structure
- main.py - Main application
- game.py - Snake game logic
- db.py - Database operations
- config.py - Database configuration
- settings.json - Game settings
- test_db.py - Database testing

## How to Run

1. Install dependencies:
   pip install pygame psycopg2-binary

2. Configure PostgreSQL connection.

3. Run the game:
   python3 main.py

## Database
PostgreSQL stores player information, game scores, levels, and leaderboard results.