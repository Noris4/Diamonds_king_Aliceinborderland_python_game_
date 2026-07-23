import time
import os
import random

additional_rules_options = ["Chishiya", "Usagi", "Aguni"]
additional_rules = []


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def tutorial():
    confirmation = ""
    clear_screen()
    print("all 5 players will choose a number between 0-100 in a lapse of 1 minute")
    input()
    print("The King of Diamonds will calculate the arithmetic mean of the chosen numbers.")
    input()
    print("Then, the King of Diamonds will multiply this mean by 0.8")
    input()
    print("The number closest to the final result will be the winner of the round")
    input()
    print("One point will be subtracted from the four losing players")
    input()
    print("all players start the game with 0 points")
    input()
    print("once a player reaches -10 points or less he will be elimated from the game")
    input()
    print("A random new rule is going to get added everytime a player gets eliminated")
    input()
    clear_screen()
    print("Aditional rules (randomly choose after a player dies): ")
    print()
    print("Chishiya: if a player chooses 0 as their number the other player will win if they choose 100")
    print("Usagi: If two or more players choose the same number, they will each lose one point")
    print("Aguni: choosing the exact number will cause the other players to lose 2 points instead of 1")
    print("")
    while confirmation != "alice":
        confirmation = input("type 'alice' if you finished reading the rules ").lower()

def additional_rules_description():
    confirmation = ""
    print("")
    print("Chishiya: if a player chooses 0 as their number the other player will win if they choose 100")
    print("Usagi: If two or more players choose the same number, they will each lose one point")
    print("Aguni: choosing the exact number will cause the other players to lose 2 points instead of 1")
    print("")
    while confirmation != "alice":
        confirmation = input("type 'alice' if you finished reading the rules ").lower()

def choose_numbers():
    clear_screen()
    players = 6
    while players > 5 or players < 0:
        try:
            players = int(input("How many players are going to play "))
            if players > 5:
                print("Maximun 5 players")
            if players == 0 or players == 1:
                if players == 1:
                    print("get some friends loser")
                exit()
        except ValueError:
            print("insert numerical value")
    names = []
    for i in range(players):
        name = input(f"INSERT THE NAME OF THE PLAYER {i+1} --> ")
        names.append(name)
    points = [0] * players
    while len(names) > 1:
        round_choices = []
        input()
        for i in range(len(names)):
            clear_screen()
            choice = -1
            print("------------------------------------------------------OPTIONS-----------------------------------------------------")
            print("")
            print("101- Rules of the game          102- active extra rules(after a player dies) ")
            print("103- extra rules description    104- current points table                                    105-  finish the game")
            print("")
            while choice < 0 or choice > 100:
                try:
                    choice = int(input(f"{names[i]} choose a number 0-100 "))
                    if choice == 101:
                        tutorial()
                    elif choice == 102:
                        print(additional_rules)
                    elif choice == 103:
                        additional_rules_description()
                    elif choice == 104:
                        print(points)
                    elif choice == 105:
                        exit()
                except ValueError:
                    print("select a numerical value 0-100")
            round_choices.append(choice)
        names, points = show_winner(round_choices, names, points, additional_rules, additional_rules_options)

    clear_screen()
    if len(names) == 1:
        print(f"{names[0]} wins the game!")
    else:
        print("Everyone was eliminated, there is no winner")


def calculate_winner(round_choices, multiplied_mean, names, valid_players):
    smallest_distance = 200
    winner_index = None
    winner_player = None
    for i in range(len(round_choices)):
        if not valid_players[i]:
            continue
        distance = abs(round_choices[i] - multiplied_mean)
        if distance < smallest_distance:
            winner_index = i
            smallest_distance = distance
            winner_player = names[i]
    smallest_distance = round(smallest_distance, 2)
    return smallest_distance, winner_player, winner_index



def show_winner(round_choices, names, points, additional_rules, additional_rules_options):
    clear_screen()
    print("Chosen numbers: ")
    for i, number in enumerate(round_choices):
        print(f"{names[i]}: {number}")
    input()
    valid_players = [True] * len(names)
    if "Usagi" in additional_rules:
        for i in range(len(round_choices)):
            if round_choices.count(round_choices[i]) > 1:
                valid_players[i] = False
        repeated_players = []
        for i in range(len(names)):
            if not valid_players[i]:
                repeated_players.append(names[i])
        if len(repeated_players) > 0:
            repeated_names_text = ", ".join(repeated_players)
            print(f"{repeated_names_text} chose the same number and are disqualified from winning this round")
            input()

    if "Chishiya" in additional_rules and 0 in round_choices and 100 in round_choices:
        if round_choices.count(100) > 1:
            print("more than one person picked 100 so they wont automatically win")
            input()
            valid_numbers = []
            for i in range(len(round_choices)):
                if valid_players[i]:
                    valid_numbers.append(round_choices[i])
            mean = sum(valid_numbers) / len(valid_numbers)
            mean = round(mean, 2)
            input()
            print(f"the mean of the numbers is {mean}")
            input()
            multiplied_mean = round(mean * 0.8, 2)
            print(f"{mean} times 0.8  is... {multiplied_mean}")
            input()
            smallest_distance, winner_player, winner_index = calculate_winner(round_choices, multiplied_mean, names, valid_players)
            if winner_player is not None:
                print(f"The closest player to '{multiplied_mean}' was:  {winner_player} with a distance of {smallest_distance}")
            else:
                print("Every player was disqualified this round -- it's a tie, nobody loses points")
            input()

        elif round_choices.count(100) == 1:
            winner_index = round_choices.index(100)
            winner_player = names[winner_index]
            smallest_distance = 0
            print(f"Someone chose 0 and someone chose 100 -- {winner_player} wins automatically!")
            input()

        else:
            valid_numbers = []
            for i in range(len(round_choices)):
                if valid_players[i]:
                    valid_numbers.append(round_choices[i])
            mean = round(sum(valid_numbers) / len(valid_numbers), 2)
            print(f"the mean of the numbers is {mean}")
            input()
            multiplied_mean = round(mean * 0.8, 2)
            print(f"{mean} times 0.8  is... {multiplied_mean}")
            input()
            smallest_distance, winner_player, winner_index = calculate_winner(round_choices, multiplied_mean, names, valid_players)
            if winner_player is not None:
                print(f"The closest player to '{multiplied_mean}' was:  {winner_player} with a distance of {smallest_distance}")
            else:
                print("Every player was disqualified this round -- it's a tie, nobody loses points")
            input()

    else:
        valid_numbers = []
        for i in range(len(round_choices)):
            if valid_players[i]:
                valid_numbers.append(round_choices[i])
        mean = round(sum(valid_numbers) / len(valid_numbers), 2)
        print(f"the mean of the numbers is {mean}")
        input()
        multiplied_mean = round(mean * 0.8, 2)
        print(f"{mean} times 0.8  is... {multiplied_mean}")
        input()
        smallest_distance, winner_player, winner_index = calculate_winner(round_choices, multiplied_mean, names, valid_players)
        if winner_player is not None:
            print(f"The closest player to '{multiplied_mean}' was:  {winner_player} with a distance of {smallest_distance}")
        else:
            print("Every player was disqualified this round -- it's a tie, nobody loses points")
        input()

    clear_screen()
    if winner_player is None:
        print("It was a tie, nobody loses points this round")
    elif "Aguni" in additional_rules and smallest_distance == 0:
        print(f"The player {winner_player} guessed the exact number")
        print("the rest of the players will lose 2 points instead of 1")
        for i in range(len(names)):
            if i != winner_index:
                points[i] -= 2
    else:
        for i in range(len(names)):
            if i != winner_index:
                points[i] -= 1

    print("Current points")
    surviving_names = []
    surviving_points = []
    for i, name in enumerate(names):
        print(f"{name}: {points[i]}")
        if points[i] <= -10:
            print("")
            print(f"the player {name} has reached -10 points or less and it has been removed from the game")
            if len(additional_rules_options) > 0:
                print("A new rule has been added to the game")
                added_rule = random.choice(additional_rules_options)
                additional_rules_options.remove(added_rule)
                additional_rules.append(added_rule)
            else:
                print("There are no more extra rules left to add")

        else:
            surviving_names.append(name)
            surviving_points.append(points[i])
    names = surviving_names
    points = surviving_points
    return names, points


def main():
    clear_screen()
    print("Welcome to certamen")
    option = 0
    while option != 1 and option != 2:
        try:
            option = int(input("1- I already know the rules of the game 2- explain me the rules:  --> "))
            if option != 1 and option != 2:
                print("pick one of the shown options")
        except ValueError:
            print("please insert a valid numeric number")
    if option == 2:
        tutorial()
        choose_numbers()
    elif option == 1:
        choose_numbers()

main()
