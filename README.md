# Tetris Game

## Demo

Demo Video: https://youtu.be/YsJvO4ByxNc

## GitHub Repository

GitHub Repo: https://github.com/shoutingwen-byte/ANGM2305-Fall-2026-W1-Tetris-Game

## Description

This project is a Tetris game developed using Python and Pygame. Players can control falling blocks, rotate them, and move them to complete horizontal lines. The goal is to clear as many lines as possible and achieve a high score.

The game includes keyboard controls, continuous horizontal movement, background music, and sound effects. It also features a scoring system, a Game Over screen, and a restart option. Players can also resize the game window by dragging its edges or corners.

## Project Structure

- `src/project.py`: Main entry point of the project. Initializes and runs the game.
- `src/main.py`: Handles game initialization, image and sound loading, keyboard input, and the main game loop.
- `src/settings.py`: Stores game settings, colors, dimensions, and asset paths.
- `src/tetris.py`: Handles the main gameplay, scoring system, line clearing, and Game Over screen.
- `src/tetromino.py`: Handles falling blocks, movement, and rotation.
- `assets/`: Contains game images, fonts, and music files.
- `requirements.txt`: Lists the Python libraries required to run the game.

## Design Considerations

The game uses a simple visual layout to keep the gameplay clear and easy to understand. The resizable window allows players to adjust the game display to their preferences and screen sizes. Background music and sound effects make the gameplay more engaging.

## Future Improvements

Future improvements could include additional visual effects, more difficulty levels, and a high score system.