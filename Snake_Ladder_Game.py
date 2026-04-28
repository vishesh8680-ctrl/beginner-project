'''
Snakes and Ladders is a most played board (10x10) game where players roll a dice to move along a numbered grid. The goal is to reach the last square first. If a player lands on a ladder, they move ahead, but if they land on a snake, they slide back.

So, as the game is quite easy to understand we can easily code them using C language to create a Snake and Ladder Project. The functionality of the code will be as follows:

1. Only two players play this game and take turns making moves alternately.
2. Random values can be generated using a dice to increase or decrease the value.
3. Points will be maintained using variables.
4. The game will end after any player attains 100 points.
*/

/*

Steps to make this game

1. Dice Number
2. The Coin Unlock at 6
3. Ladder at Different number and snake at different number
4. If the sum == 100 player

'''
import random
import time

def ladder_snake(pos):
    # Ladders
    if pos == 3:
        print(f"  Ladder! Climbing from {pos} to 27")
        return 27
    if pos == 21:
        print(f"  Ladder! Climbing from {pos} to 41")
        return 41
    if pos == 44:
        print(f"  Ladder! Climbing from {pos} to 58")
        return 58
    if pos == 56:
        print(f"  Ladder! Climbing from {pos} to 71")
        return 71
    if pos == 75:
        print(f"  Ladder! Climbing from {pos} to 92")
        return 92
    if pos == 87:
        print(f"  Ladder! Climbing from {pos} to 95")
        return 95

    # Snakes
    if pos == 8:
        print(f"  Snake! Sliding from {pos} to 5")
        return 5
    if pos == 27:
        print(f"  Snake! Sliding from {pos} to 14")
        return 14
    if pos == 43:
        print(f"  Snake! Sliding from {pos} to 31")
        return 31
    if pos == 64:
        print(f"  Snake! Sliding from {pos} to 7")
        return 7
    if pos == 85:
        print(f"  Snake! Sliding from {pos} to 73")
        return 73
    if pos == 98:
        print(f"  Snake! Sliding from {pos} to 29")
        return 29

    return pos


def dice_num():
    # Random number from 1 to 6
    return random.randint(1, 6)


def main():
    pos1 = 0
    pos2 = 0

    print("========== SNAKE AND LADDER GAME ==========\n")

    P1 = input("Enter the name of Player 1: ")
    P2 = input("Enter the name of Player 2: ")

    print("\n========== GAME START ==========\n")

    turn = 1   # 1 for Player1, 2 for Player2

    while pos1 < 100 and pos2 < 100:

        if turn == 1:
            print(f"\n{P1}'s Turn:")
            input("Press Enter to roll the dice...")

            dice = dice_num()
            print(f"Dice rolled: {dice}")

            newPos = pos1 + dice

            # Check overshoot
            if newPos > 100:
                print(f"Need exact number to win! Position remains {pos1}")
            else:
                pos1 = newPos
                print(f"Position after dice: {pos1}")

                # Check ladder or snake
                pos1 = ladder_snake(pos1)
                print(f"Final Position: {pos1}")

                if pos1 == 100:
                    print(f"\n*** {P1} WINS! ***")
                    break

            turn = 2

        else:
            print(f"\n{P2}'s Turn:")
            input("Press Enter to roll the dice...")

            dice = dice_num()
            print(f"Dice rolled: {dice}")

            newPos = pos2 + dice

            # Check overshoot
            if newPos > 100:
                print(f"Need exact number to win! Position remains {pos2}")
            else:
                pos2 = newPos
                print(f"Position after dice: {pos2}")

                # Check ladder or snake
                pos2 = ladder_snake(pos2)
                print(f"Final Position: {pos2}")

                if pos2 == 100:
                    print(f"\n*** {P2} WINS! ***")
                    break

            turn = 1

        time.sleep(1)

    print("\n========== GAME OVER ==========")
    print("Final Scores:")
    print(f"{P1}: {pos1}")
    print(f"{P2}: {pos2}")


# Program start
if __name__ == "__main__":
    main()