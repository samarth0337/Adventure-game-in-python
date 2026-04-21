# The Mysterious Labyrinth

A text-based adventure game built in Python using the `random` module.

**Author**: SAMARTH DASARE

## Overview
"The Mysterious Labyrinth" is an interactive, text-based adventure game where the player takes on the role of a brave adventurer seeking fortune. As you explore deeper into the dungeon, you face random events, deadly traps, unexpected treasures, and varying enemies. Your decisions and a touch of luck determine how long you survive and the fortune you leave with.

## Features
* **Randomized Outcomes**: The game utilizes Python's `random` module to control enemy spawns, random event triggers, treasure chest contents, trap damage, and combat damage variation.
* **Combat System**: Turn-based combat where players can attack or attempt a risky retreat. Enemies have varying stats (HP, attack), and the combat outcome is tied to random percentage probabilities.
* **Health and Inventory System**: Track HP, Potions, and Gold dynamically.
* **Interactive Command Menu**: Easy-to-use numbered menu system handled by conditionals.

## Requirements
* Python 3.x or higher
* Standard Python libraries (`random`, `time`, `sys` are included with basic Python installation)

## How to Play
1. Open your terminal or command prompt.
2. Navigate to the game folder where `adventure_game.py` is located.
3. Run the following command:
   ```bash
   python adventure_game.py
   ```
4. Follow the on-screen instructions, type the corresponding number for your choice, and hit `Enter`.

## Game Mechanics
* **1. Explore Deeper**: Leads to a random event:
  * Treasure Room (30%)
  * Enemy Encounter (40%) - *Goblin, Skeleton, or Orc*
  * Empty Room (20%)
  * Trap (10%)
* **2. Rest and Heal**: Consume a limited potion to regain random amounts of health.
* **3. Flee**: End the game with the amount of gold you currently possess.

Good luck, Adventurer!
