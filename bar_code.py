import os
import json
import barcode
from barcode.writer import ImageWriter




barcode_history = []



def clear_screen():
    os.system("cls")

def header_version():
    print("|"*50)
    print(f'{"bar & Barcode v0.1.0":^50}')
    print(f'{"Developed by Arif Rahman Hakim":^50}')
    print("|"*50)

def wait_enter():
    input("press enter to continue")
    clear_screen()

def save_history():
    os.makedirs("./database",exist_ok=True)
    with open("./database/barcode_history.json","w") as file:
        json.dump(barcode_history,file,indent=4)

def load_history():
    global barcode_history

    os.makedirs("./database", exist_ok=True)
    os.makedirs("./output/barcode", exist_ok=True)
    
    try:
        with open("./database/barcode_history.json","r") as file_load:
            barcode_history = json.load(file_load)
    except FileNotFoundError:
        barcode_history = []

    except json.JSONDecodeError:
        barcode_history = []
    

def menu():
    while True:
        clear_screen()
        header_version()
        print("\n1. Generate Barcode")
        print("2. View History")
        print("3. Search History")
        print("4. Edit History")
        print("5. Delete History")
        print("6. Back to Main Menu\n")
        choose = input("Please select 1,2,3,4 or 5: ")
        if choose == "1":
            clear_screen()
            header_version()

            print("\nGenerate Barcode")
            file_name = input("Please input Barcode Name : ").strip().lower()
            barcode_data = input("Please input a URL/Text : ").strip().lower()
            if len(file_name) == 0:
                print("Please Input A Name")
                wait_enter()
                continue
            elif len(barcode_data) == 0:
                print("Please Input A URL or Text")
                wait_enter()
                continue
            duplicate = False
            for bar in barcode_history:
                if bar["file_name"].lower() == file_name.lower():
                    duplicate = True
                    break
            if duplicate:
                print("File name already exists")
                wait_enter()
                continue
            else:    
                barcode_history.append({"file_name":file_name,
                               "barcode_data": barcode_data})
            save_history()
            img = barcode.get(
                "code128",
                barcode_data,
                writer=ImageWriter())
            img.save(f"./output/barcode/{file_name}")

            print(f'\n{":::::: barcode ::::::":^50}\n')
            print(f'{  " Created Successfully":^50}')
            print(f'\n{":::::::::::::::::::::":^50}\n')

            wait_enter()

        elif choose == "2":
            clear_screen()
            if len(barcode_history) == 0:
                print("No Data , Please input some data")
            else:
                print("List of Barcode Codes\n")
                for num,bar in enumerate(barcode_history,start=1):
                    print(f'No           :{num}')
                    print(f'Name         :{bar["file_name"]}')
                    print(f'URL/Text     :{bar["barcode_data"]}\n')
                        
            wait_enter()

        elif choose == "3":
            clear_screen()

            if len(barcode_history) == 0:
                print("No Data")
                wait_enter()

            else:
                keyword = input("Search Name : ").lower()
                found = False
                for bar in barcode_history:
                    if keyword.lower() in bar["file_name"].lower():
                        found = True
                        print(f'\nName       : {bar["file_name"]}')
                        print(f'URL/Text   : {bar["barcode_data"]}')
                if not found:
                    print("File not found")
                wait_enter()

        elif choose == "4":
            clear_screen()
            if len(barcode_history) == 0:
                print("No Data")
                wait_enter()
            else:
                print("List of Barcode")
                for num, bar in enumerate(barcode_history,start=1):
                    print(f"No {num}. {bar["file_name"]}")

                try:
                    edit_item = int(input("Which Number you want to edit : "))
                except ValueError:
                    print("Invalid")
                    wait_enter()
                    continue

                if 1<= edit_item <= len(barcode_history):
                    selected_item = barcode_history[edit_item - 1]
                    print("\nCurrent Data")
                    print(f"Name     : {selected_item["file_name"]}")
                    print(f"URL/Text : {selected_item["barcode_data"]}")

                    new_name = input("New Name : ").strip().lower()
                    if len(new_name) == 0:
                        print("Input A Name")
                        wait_enter()
                        continue
                    duplicate = False
                    for bar in barcode_history:
                        if bar is not selected_item:
                            if bar["file_name"].lower() == new_name.lower():
                                duplicate = True
                                break
                    if duplicate:
                        print("File Name Already Exists")
                        wait_enter()
                        continue
                    
                    new_barcode_data  = input("new barcode  : ").strip()
                    if len(new_barcode_data) == 0:
                        print("Input A URL/Text")
                        wait_enter()
                        continue
                    duplicate = False
                    for bar in barcode_history:
                        if bar is not selected_item:
                            if bar["barcode_data"].lower() == new_barcode_data.lower():
                                duplicate = True
                                break
                    if duplicate:
                        print("File URL Already Exists")
                        wait_enter()
                        continue

                    old_name = selected_item["file_name"]
                    old_path = f"./output/barcode/{old_name}.png"
                    new_path = f"./output/barcode/{new_name}"
                    
                    if os.path.exists(old_path):
                        try:
                            os.rename(old_path,new_path)
                        except OSError:
                            print("Cannot rename file.")
                    try:
                        img = barcode.get(
                            "code128",
                            new_barcode_data,
                            writer=ImageWriter())
                        img.save(new_path)
                    except OSError:
                        print("Try again")

                    selected_item["file_name"] = new_name
                    selected_item["barcode_data"] = new_barcode_data

                    save_history()

                    print(f'\n{":::::: bar Code ::::::":^50}\n')
                    print(f'{"bar Update Successfully":^50}')
                    print(f'\n{":::::::::::::::::::::":^50}\n')
                    wait_enter()
                else:
                    print("Invalid Number")
                    wait_enter()
                    continue

        elif choose == "5":
            clear_screen()
            if len(barcode_history) == 0:
                print("No Data")
                wait_enter()
            else:
                print("List of bar Code")

                for num, name in enumerate(barcode_history,start=1):
                    print(f"{num}.      {name["file_name"]}\n")
                try:


                    delete_item = int(input("please select number to delete : "))
                    
                
                    
                    if 1 <= delete_item <= len(barcode_history):
                        delete_name = barcode_history[delete_item - 1]["file_name"]
                        file_path = f"./output/barcode/{delete_name}.png"

                        confirm = input("Are you sure? (Y/N) : ").upper()
                        if confirm == "Y":
                            del barcode_history[delete_item - 1]
                            if os.path.exists(file_path):
                                os.remove(file_path)
                            else:
                                print("bar image not found.")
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

def exit_program():
    print(f'\n{"Thank You":^50}')
    print(f'{"::: Arif Rahman Hakim @2026 :::":^50}')


load_history()
clear_screen()