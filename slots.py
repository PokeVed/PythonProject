import random


def spin_row():
    symbols =['🍒' ,'🍉' ,'🍋' ,'🔔' ,'⭐']
    result=[random.choice(symbols) for symbol in range(3)]
    return result

def print_row(row):
    print("***************")
    print(" | ".join(row))
    print("****************")


def getpayout(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == "🍉":
            return bet * 4
        elif row[0] == "🍋":
            return bet * 5
        elif row[0] == '⭐':
            return bet * 10
        else:
            return bet * 20

    else:
        return 0

def main():
    balance = 100
    print("*********************************")
    print("Welcome to slots")
    print("You will start with 100 dollars")
    print("Symbols: 🍒 🍉 🍋 🔔 ⭐")
    print("**********************************")

    while balance > 0:
        print(f"Current balance: ${balance}")
        bet=input("Enter your bet: ")
        if not bet.isdigit():
            print("Enter a valid bet")
            continue



        bet = int(bet)
        if bet > balance:
            print("Insufficient funds")
            continue
        if bet <=0:
            print("Please enter a valid bet")

        balance -= bet
        row = spin_row()
        print("spinning.....\n")
        print_row(row)

        payout = getpayout(row,bet)

        if payout > 0:
            print(f"You won ${payout:}")
        else:
            print("Blehh loserrr")
        balance +=payout
        play_again = input("Do you want to play again? (y/n): ").lower()
        if play_again=='n':
            break





if __name__ == "__main__":
    main()















































































