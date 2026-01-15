import random
import time

BOARD_SIZE = 30


def roll_dice():
    print("Mes kaulinu...")
    time.sleep(1)
    result = random.randint(1, 6)
    print("Uzkrita:", result)
    return result


def show_board(players):
    print("\nSpeles laukums:")
    for i in range(BOARD_SIZE):
        players_here = []
        for p in players:
            if p["position"] == i:
                players_here.append(str(p["id"] + 1))

        if len(players_here) > 0:
            print(f"[{i+1}] - Speletaji: {', '.join(players_here)}")
        elif i == 5 or i == 15 or i == 25:
            print(f"[{i+1}] BONUSS")
        elif i == 10 or i == 20:
            print(f"[{i+1}] SODS")
        elif i == BOARD_SIZE - 1:
            print(f"[{i+1}] FINISS")


def show_players(players):
    print("\nSpeletaju pozicijas:")
    for p in players:
        print(f"Speletajs {p['id']+1}: pozicija {p['position']+1}")


def play_game():
    print("Kaulina Piedzivujums")

    num_players = int(input("Cik speletaji? (1-4): "))

    players = []
    for i in range(num_players):
        players.append({"id": i, "position": 0})

    current = 0
    winner = None

    while winner == None:
        print("\n\n")
        show_board(players)
        show_players(players)

        print(f"\nSpeletaja {current+1} gajiens")
        input("Nospied ENTER lai mestu kaulinu...")

        dice = roll_dice()

        players[current]["position"] = players[current]["position"] + dice
        if players[current]["position"] >= BOARD_SIZE - 1:
            players[current]["position"] = BOARD_SIZE - 1

        print(f"Speletajs {current+1} parvietojas uz {players[current]['position']+1}")

        if players[current]["position"] == BOARD_SIZE - 1:
            winner = current
            break

        pos = players[current]["position"]
        if pos == 5 or pos == 15 or pos == 25:
            print("Bonuss! Met vel vienu reizi!")
            time.sleep(1)
            dice = roll_dice()
            players[current]["position"] = players[current]["position"] + dice
            if players[current]["position"] >= BOARD_SIZE - 1:
                players[current]["position"] = BOARD_SIZE - 1
                winner = current
                break
            print(
                f"Speletajs {current+1} parvietojas uz {players[current]['position']+1}"
            )
        elif pos == 10:
            print("Sods! Atpakal 3 laucinus")
            players[current]["position"] = players[current]["position"] - 3
            if players[current]["position"] < 0:
                players[current]["position"] = 0
        elif pos == 20:
            print("Sods! Atpakal 2 laucinus")
            players[current]["position"] = players[current]["position"] - 2
            if players[current]["position"] < 0:
                players[current]["position"] = 0

        time.sleep(1)
        current = current + 1
        if current >= num_players:
            current = 0

    print("\n\n")
    print(f"Speletajs {winner+1} uzvar!")


play_game()
