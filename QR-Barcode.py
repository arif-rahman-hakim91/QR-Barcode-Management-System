import os
import qrcode
import json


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

def save_history():
    with open("./database/qr_history.json","w") as file:
        json.dump(qr_history,file,indent=4)

def load_history():
    global qr_history
    try:
        with open("./database/qr_history.json","r") as file_load:
            qr_history = json.load(file_load)
    except FileNotFoundError:
        qr_history = []

    except json.JSONDecodeError:
        qr_history = []

def qr_code():
    while True:
        clear_screen()
        header_version()
        print("\n1. Generate QR Code")
        print("2. View QR History")
        print("3. Search QR History")
        print("4. Edit QR History")
        print("5. Delete QR History")
        print("6. Back to Main Menu\n")
        choose = input("Please select 1,2,3,4 or 5: ")
        if choose == "1":
            clear_screen()
            header_version()

            print("\nGenerate QR Code")
            file_name = input("Please input QR Name : ")
            file_url = input("Please input a URL/Text : ")
            if len(file_name) == 0:
                print("Please Input A Name")
                wait_enter()
                continue
            elif len(file_url) == 0:
                print("Please Input A URL or Text")
                wait_enter()
                continue
            duplicate = False
            for qr in qr_history:
                if qr["file_name"].lower() == file_name.lower():
                    duplicate = True
                    break
            if duplicate:
                print("File name already exists")
                wait_enter()
                continue
            else:    
                qr_history.append({"file_name":file_name,
                               "file_url": file_url})
            save_history()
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

            if len(qr_history) == 0:
                print("No Data")
                wait_enter()

            else:
                keyword = input("Search Name : ").lower()
                found = False
                for qr in qr_history:
                    if keyword.lower() in qr["file_name"].lower():
                        found = True
                        print(f'\nName       : {qr["file_name"]}')
                        print(f'URL/Text   : {qr["file_url"]}')
                if not found:
                    print("File not found")
                wait_enter()

        elif choose == "4":
            clear_screen()
            if len(qr_history) == 0:
                print("No Data")
                wait_enter()
            else:
                print("List of QR Code")
                for num, qr in enumerate(qr_history,start=1):
                    print(f"No {num}. {qr["file_name"]}")

                try:
                    edit_item = int(input("Which Name you want to edit : "))
                except ValueError:
                    print("Invalid")
                    wait_enter()
                    continue

                if 1<= edit_item <= len(qr_history):
                    selected_item = qr_history[edit_item - 1]
                    print("\nCurrent Data")
                    print(f"Name     : {selected_item["file_name"]}")
                    print(f"URL/Text : {selected_item["file_url"]}")

                    new_name = input("New Name : ")
                    if len(new_name) == 0:
                        print("Input A Name")
                        wait_enter()
                        continue
                    duplicate = False
                    for qr in qr_history:
                        if qr is not selected_item:
                            if qr["file_name"].lower() == new_name.lower():
                                duplicate = True
                                break
                    if duplicate:
                        print("File Name Already Exists")
                        wait_enter()
                        continue
                    
                    new_url  = input("New URL  : ")
                    if len(new_url) == 0:
                        print("Input A URL/Text")
                        wait_enter()
                        continue
                    duplicate = False
                    for qr in qr_history:
                        if qr is not selected_item:
                            if qr["file_url"].lower() == new_url.lower():
                                duplicate = True
                                break
                    if duplicate:
                        print("File URL Already Exists")
                        wait_enter()
                        continue

                    old_name = selected_item["file_name"]
                    old_path = f"./output/qrcode/{old_name}.png"
                    new_path = f"./output/qrcode/{new_name}.png"
                    
                    if os.path.exists(old_path):
                        try:
                            os.rename(old_path,new_path)
                        except OSError:
                            print("Cannot rename file.")
                    img = qrcode.make(new_url)
                    img.save(new_path)

                    selected_item["file_name"] = new_name
                    selected_item["file_url"] = new_url

                    save_history()

                    print(f'\n{":::::: QR Code ::::::":^50}\n')
                    print(f'{"QR Update Successfully":^50}')
                    print(f'\n{":::::::::::::::::::::":^50}\n')
                    wait_enter()
                else:
                    print("Invalid Number")
                    wait_enter()
                    continue




        elif choose == "5":
            clear_screen()
            if len(qr_history) == 0:
                print("No Data")
                wait_enter()
            else:
                print("List of QR Code")

                for num, name in enumerate(qr_history,start=1):
                    print(f"{num}.      {name["file_name"]}\n")
                try:


                    delete_item = int(input("please select number to delete : "))
                    
                
                    
                    if 1 <= delete_item <= len(qr_history):
                        delete_name = qr_history[delete_item - 1]["file_name"]
                        file_path = f"./output/qrcode/{delete_name}.png"

                        confirm = input("Are you sure? (Y/N) : ").upper()
                        if confirm == "Y":
                            del qr_history[delete_item - 1]
                            if os.path.exists(file_path):
                                os.remove(file_path)
                            else:
                                print("QR image not found.")
                            save_history()

                            print(f"\n{delete_name} deleted successfully.")
                        elif confirm == "N":
                            print("Delete cancelled")
                        else:
                            print("\nInvalid input")
                            

                    else:
                        print(f"{delete_item} Invalide Number.")
                    wait_enter()
                except ValueError:
                        print("Invalid Number\n")
                        wait_enter()
        
        elif choose == "6":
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


load_history()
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
