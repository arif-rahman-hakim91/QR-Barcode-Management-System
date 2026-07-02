import os




def clear_screen():
    os.system("cls")

def opening():
    print("|"*50)
    print(f'{"QR & Barcode":^50}')
    print("|"*50)

def main_menu():
    opening()
    print(f'{"1. QR Code     ":^50}')
    print(f'{"2. Barcode     ":^50}')
    print(f'{"3. Exit Program":^50}\n')
def wait_enter():
    input("press enter to continue")
    clear_screen()
def qr_code():
    while True:
        clear_screen()
        opening()
        print("\n1. Menu QR Code")
        print("2. Back to Main Menu")
        choose = input("Select Menu qr : ")
        if choose == "1":
            clear_screen()
            opening()

            print("\nGenerate QR Code")
            qr_file = input("Please insert a Text : ")

            print("\n:::::: QR Code ::::::\n")
            print(qr_file)

            wait_enter()

        elif choose == "2":
            clear_screen()
            break
        else:
            print("Please input 1 or 2 ")
            wait_enter()

def barcode():
    opening()
    print("\nMenu Barcode")
    wait_enter()
def exit_program():
    print(f'\n{"Thank You":^50}')
    print(f'{"::: Arif Rahman Hakim @2026 :::":^50}')


clear_screen()
while True:
    main_menu()
    choose = input("Select Number Menu : ")
    if choose == "1":
        qr_code()
    elif choose == "2":
        barcode()
    elif choose == "3":
        exit_program()
        break
    else:
        print("Ops sorry, please try again")
        wait_enter()

