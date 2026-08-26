import os
import qr_code
import bar_code


def clear_screen():
    os.system("cls")

def header_version():
    print("|"*50)
    print(f'{"QR & Barcode v0.1.0":^50}')
    print(f'{"Developed by Arif Rahman Hakim":^50}')
    print("|"*50)

def main_menu():
    header_version()
    print(f'{"1. QR Code     ":^50}')
    print(f'{"2. Barcode     ":^50}')
    print(f'{"3. Exit Program":^50}\n')
def wait_enter():
    input("press enter to continue")
    clear_screen()

def exit_program():
    print(f'\n{"Thank You":^50}')
    print(f'{"::: Arif Rahman Hakim @2026 :::":^50}')

clear_screen()
while True:
    main_menu()
    choose = input("Please select 1,2 or 3 : ")
    if choose == "1":
        qr_code.menu()
    elif choose == "2":
        bar_code.menu()
    elif choose == "3":
        exit_program()
        break
    else:
        print("Input 1,2 or 3, please try again")
        wait_enter()
