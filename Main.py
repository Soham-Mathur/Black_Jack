#IMPORTS
import math
import os
import random as random

#ERRORS
class BetError(Exception):
    pass

#PLAYERS
Players = {}
Starting_Bankroll = 1500

with open("Players.txt", "a+") as file:
    file.seek(0)
    for line in file:
        if ":" in line:
            player_name, player_money = line.strip().split(":")
            Players[player_name] = int(player_money)

name = input("Enter your username: ").strip().capitalize()

if name in Players:
    print(f"Welcome {name}!!\n"
          f"Your bankroll is ${Players[name]}")
else:
    Players[name] = Starting_Bankroll
    print(f"Hello {name}!!\n"
          f"Starting bankroll: ${Players[name]}")

    with open("Players.txt", "a") as player:
        player.write(f"{name}:{Players[name]}\n")

Min_Bet, Max_Bet = 50, 5000

Ranks = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")
Suits = ("S", "H", "D", "C")

Wins = {"win": 1, "blackjack": 1.5, "push": 0, "lose": -1}

Win_Result = {"win": "YOU WIN! :)", "blackjack": "BLACKJACK! (pays 3 to 2)",
               "lose": "DEALER WINS :(", "push": "PUSH (bet returned) -_-"}

Rank = random.choice(Ranks)
Suit = random.choice(Suits)

print(f"""
 _______________
| {Rank}             |
|               |
|               |
|       {Suit}       |
|               |
|               |
|             {Rank} |
|_______________|""")

