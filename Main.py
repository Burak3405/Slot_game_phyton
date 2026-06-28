import random
import time
from colorama import init, Fore, Style

def spin_row():
    symbols = ["🍒","🍑","🍇","🍍","🔔"]
    
    return[random.choice(symbols) for _ in range(3)]
        

def print_row(row):
    print(" | ".join(row))
    

def get_payout(row,bet):
    if row[0] == row[1] ==row[2]:
        if row[0] =="🍒":
            return bet * 3
        if row[0] =="🍑":
            return bet * 2
        if row[0] =="🍇":
            return bet * 4
        if row[0] =="🍍":
            return bet * 5
        if row[0] =="🔔":
            return bet * 10
    return 0

def main():
    balance = 100
    
    print(" -------------------------")
    print(" WELCOME TO THE SLOT HAVEN") 
    print(" -------------------------")
    print("Symbols: 🍒 🍑 🍇 🍍 🔔")
    print()
    
    while balance > 0:
        print(f"Your balance is {balance} ")

        bet = input("Enter your bet: ")
        
        if not bet.isdigit():
            print("Invalid input ")
            continue
        
        bet = int(bet)
        
        if bet > balance:
            print("You dont have enough money")
            continue
        
        elif bet <= 0 :
            print("Invalid input")
            continue
        
        balance -= bet

        row = spin_row()
        print("Spinning.....\n ")
        time.sleep(1)
        print_row(row)
        
        payout = get_payout(row,bet)
        if payout > 0:
            print(f"{Fore.GREEN}Yeeeeeees!!! you win {payout}!{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}Nooooooo!!! you lose{Style.RESET_ALL}")

        balance += payout

        play_again = input("Do you wanna spin again (Y/N)").upper()
        if play_again != "Y":
            break
    
    print(f"Your final balance is : {balance}")
if __name__ == "__main__":
    main()