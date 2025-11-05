from Player import Player

def main():

    welcome_screen_list = welcome_screen()
    player_name = welcome_screen_list[0]
    difficulty = welcome_screen_list[1]

    player = initialize_character(player_name,difficulty)
    print_stats(player)





def print_stats(player):
    print("----------------------------")
    print("-Player Info and Stats-")
    print("Name: ",player.name)
    print("Health Points: ",player.health_points)
    print("Attack Damage: ",player.attack_damage)
    print("Damage Negation: ",player.damage_negation)

def initialize_character(player_name,difficulty):
    start_hp = 1
    start_ad = 1
    start_dn = 1
    if difficulty.lower() == "easy":
        start_hp = 150
        start_ad = 15
        start_dn = 15
    elif difficulty.lower() == "medium":
        start_hp = 100
        start_ad = 10
        start_dn = 10
    elif difficulty.lower() == "hard":
        start_hp = 50
        start_ad = 5
        start_dn = 5

    return Player(player_name, start_hp,start_ad,start_dn)

def welcome_screen():
    print("-Welcome To Rouge Adventure-")
    print("----------------------------")
    print("-Please Enter Your Desired Player Name-")
    player_name = input(": ")
    print("-Please Enter Your Desired Difficulty Level (Easy,Medium,Hard)-")
    difficulty = input(":")
    while (difficulty.lower() != "easy") and (difficulty.lower() != "medium") and (difficulty.lower() != "hard"):
        print("-Enter One Of The Three (Easy,Medium,Hard)-")
        difficulty = input(":")
    return [player_name,difficulty]


main()


