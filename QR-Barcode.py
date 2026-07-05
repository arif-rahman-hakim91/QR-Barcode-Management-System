import os
import qrcode


qr_history = []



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
def qr_code():
    while True:
        clear_screen()
        header_version()
        print("\n1. Menu QR Code")
        print("2. View QR History")
        print("3. Back to Main Menu\n")
        choose = input("Please select 1,2 or 3: ")
        if choose == "1":
            clear_screen()
            header_version()

            print("\nGenerate QR Code")
            file_name = input("Please input QR Name : ")
            file_url = input("Please input a URL/Text : ")
            qr_history.append({"file_name":file_name,
                               "file_url": file_url})
            img = qrcode.make(file_url)
            img.save(f"./output/qrcode/{file_name}.png")

            print(f'\n{":::::: QR Code ::::::":^50}\n')
            print(f'{"QR Created Successfully":^50}')
            print(f'\n{":::::::::::::::::::::":^50}\n')

            wait_enter()

        elif choose == "2":
            clear_screen()
            if len(qr_history) == 0:
                print("No Data , Please input some data")
            else:
                print("List of QR Codes\n")
                for num,qr in enumerate(qr_history,start=1):
                    print(f'No           :{num}')
                    print(f'Name         :{qr["file_name"]}')
                    print(f'URL/Text     :{qr["file_url"]}\n')
                
            wait_enter()
        elif choose == "3":
            clear_screen()
            break
        else:
            print("Please input 1,2 or 3 ")
            wait_enter()

def barcode():
    header_version()
    print("\nMenu Barcode")
    wait_enter()
def exit_program():
    print(f'\n{"Thank You":^50}')
    print(f'{"::: Arif Rahman Hakim @2026 :::":^50}')


clear_screen()
while True:
    main_menu()
    choose = input("Please select 1,2 or 3 : ")
    if choose == "1":
        qr_code()
    elif choose == "2":
        barcode()
    elif choose == "3":
        exit_program()
        break
    else:
        print("Input 1,2 or 3, please try again")
        wait_enter()
