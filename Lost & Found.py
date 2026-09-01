import csv
#===============Lost Items==================================
def report_lost_item():

    print("=" * 45)
    print("          REPORT LOST ITEM")
    print("=" * 45)

    item_id = input("Enter item ID: ")
    item_name = input("Enter item name: ")
    category = input("Enter category: ") 
    location = input("Enter lost location: ")
    date = input("Enter lost date: ")
    reported_by = input("Enter your name: ")

    fp = open("lost_found.csv","a",newline="")
    csw = csv.writer(fp)

    csw.writerow([item_id,item_name,category,location,date,"Lost",reported_by])
    fp.close()

    print("=" * 45)
    print("Lost item reported successfully!")
    print("Item ID:", item_id)
    print("=" * 45)

#=======================Found Items======================
def report_found_item():

    print("=" * 45)
    print("          REPORT FOUND ITEM")
    print("=" * 45)

    item_id = input("Enter item ID: ")
    item_name = input("Enter item name: ")
    category = input("Enter category: ") 
    location = input("Enter found location: ")
    date = input("Enter found date: ")
    reported_by = input("Enter your name: ")

    fp = open("lost_found.csv","a",newline="")
    csw = csv.writer(fp)

    csw.writerow([item_id,item_name,category,location,date,"Found",reported_by])
    fp.close()

    print("=" * 45)
    print("Found item reported successfully!")
    print("=" * 45)

#====================View/Display Items=======================
def display_items():

    while True:

        print("=" * 45)
        print("              VIEW ITEMS")
        print("=" * 45)

        print("1. Display Lost Items")
        print("2. Display Found Items")
        print("3. Display Claimed Items")
        print("4. Display All Items")
        print("5. Back")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            status = "Lost"

        elif choice == 2:
            status = "Found"

        elif choice == 3:
            status = "Claimed"

        elif choice == 4:
            status = "All"

        elif choice == 5:
            print("Back to Main Menu")
            return

        else:
            print("Invalid choice!")
            continue

        fp = open("lost_found.csv", "r", newline="")
        csr = csv.reader(fp)

        found = False

        for row in csr:

            if status == "All" or row[5] == status:

                found = True

                print("-" * 45)
                print("Item ID      :", row[0])
                print("Item Name    :", row[1])
                print("Category     :", row[2])
                print("Location     :", row[3])
                print("Date         :", row[4])
                print("Status       :", row[5])
                print("Reported By  :", row[6])
                print("-" * 45)

        fp.close()

        if found == False:

            print("=" * 45)

            if status == "Lost":
                print("No lost items found.")

            elif status == "Found":
                print("No found items.")

            elif status == "Claimed":
                print("No claimed items.")

            else:
                print("No items found.")

            print("=" * 45)

        print()

#====================Search Items===========================
def search_item():

    while True:

        print("=" * 45)
        print("              SEARCH ITEM")
        print("=" * 45)

        print("1. Search Lost Item")
        print("2. Search Found Item")
        print("3. Search Claimed Item")
        print("4. Search All Items")
        print("5. Back")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            status = "Lost"
            search_value = input("Enter Lost Item ID: ")

        elif choice == 2:
            status = "Found"
            search_value = input("Enter Found Item ID: ")

        elif choice == 3:
            status = "Claimed"
            search_value = input("Enter Claimed Item ID: ")

        elif choice == 4:
            status = "All"
            search_value = input("Enter Item Name: ")

        elif choice == 5:
            print("Back to Main Menu")
            return

        else:
            print("Invalid choice!")
            continue

        fp = open("lost_found.csv", "r", newline="")
        csr = csv.reader(fp)

        found = False

        for row in csr:

            if status == "Lost" and row[0] == search_value and row[5] == "Lost":
                found = True

            elif status == "Found" and row[0] == search_value and row[5] == "Found":
                found = True

            elif status == "Claimed" and row[0] == search_value and row[5] == "Claimed":
                found = True

            elif status == "All" and row[1].lower() == search_value.lower():
                found = True

            else:
                continue

            print("-" * 45)
            print("Item ID      :", row[0])
            print("Item Name    :", row[1])
            print("Category     :", row[2])
            print("Location     :", row[3])
            print("Date         :", row[4])
            print("Status       :", row[5])
            print("Reported By  :", row[6])
            print("-" * 45)

        fp.close()

        if found == False:
            print("=" * 45)
            print("Item not found.")
            print("=" * 45)

        print()

#========================Claim Items==========================
def claim_item():
    print("=" * 45)
    print("              CLAIM ITEM")
    print("=" * 45)

    item_id = input("Enter Found Item ID: ")

    fp = open("lost_found.csv","r",newline="")
    csr = csv.reader(fp)

    rows = []
    found = False

    for row in csr:

        if row[0] == item_id and row[5] == "Found":
            found = True

            print("-" * 45)
            print("Item ID      :", row[0])
            print("Item Name    :", row[1])
            print("Category     :", row[2])
            print("Location     :", row[3])
            print("Date         :", row[4])
            print("Status       :", row[5])
            print("Reported By  :", row[6])
            print("-" * 45)

            confirm = input("Do you want to claim this item?(yes/no):")

            if confirm.lower() == "yes":
                row[5] = "Claimed"
                print("Item claimed Successfully!")

        rows.append(row)

    fp.close()

    if found == False:
        print("Item not found.")

    else:
        fp = open("lost_found.csv","w",newline="")
        csw = csv.writer(fp)

        csw.writerows(rows)

        fp.close()

    print("=" * 45)

#====================Update Items===========================
def update_item():
    while True:

        print("=" * 45)
        print("              UPDATE ITEM")
        print("=" * 45)

        print("1. Update Lost Item")
        print("2. Update Found Item")
        print("3. Update Claimed Item")
        print("4. Update Both(Lost & Found)")
        print("5. Back")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            status = "Lost"
            item_id = input("Enter Lost Item ID: ")

        elif choice == 2:
            status = "Found"
            item_id = input("Enter Found Item ID: ")

        elif choice == 3:
            status = "Claimed"
            item_id = input("Enter Claimed Item ID: ")

        elif choice == 4:
            status = "Both"
            item_id = input("Enter Item ID: ")

        elif choice == 5:
            print("Back to Main Menu")
            return

        else:
            print("Invalid choice!")
            continue

        fp = open("lost_found.csv", "r", newline="")
        csr = csv.reader(fp)

        rows = []
        found = False

        for row in csr:

            if row[0] == item_id and (
                row[5] == status or
                (status == "Both" and row[5] in ["Lost", "Found"])
            ):

                found = True

                print("-" * 45)
                print("Current Item Details")
                print("Item ID      :", row[0])
                print("Item Name    :", row[1])
                print("Category     :", row[2])
                print("Location     :", row[3])
                print("Date         :", row[4])
                print("Status       :", row[5])
                print("Reported By  :", row[6])
                print("-" * 45)

                confirm = input("Are you sure you want to Update the items? (yes/no): ")
                if confirm.lower() == "yes":

                    print("Enter New Details")

                    row[1] = input("Enter new item name: ")
                    row[2] = input("Enter new category: ")
                    row[3] = input("Enter new location: ")
                    row[4] = input("Enter new date: ")
                    row[6] = input("Enter new name: ")

                    print("=" * 45)
                    print("Item updated successfully!")
                    print("=" * 45)

                else:
                    print("Update operation cancelled.")

            rows.append(row)

        fp.close()

        if found == False:
            print("=" * 45)
            print("Item not found.")
            print("=" * 45)

        else:
            fp = open("lost_found.csv", "w", newline="")
            csw = csv.writer(fp)

            csw.writerows(rows)

            fp.close()

        print()

#====================Delete History===========================
def view_delete_history():
    print("=" * 45)
    print("            DELETE HISTORY")
    print("=" * 45)

    fp = open("delete_history.csv", "a", newline="")
    fp.close()

    found = False

    for row in csr:

        found = True

        print("-" * 45)
        print("Item ID      :", row[0])
        print("Item Name    :", row[1])
        print("Category     :", row[2])
        print("Location     :", row[3])
        print("Date         :", row[4])
        print("Status       :", row[5])
        print("Reported By  :", row[6])
        print("Deleted By   :", row[7])
        print("Deleted Date :", row[8])
        print("-" * 45)

    fp.close()

    if found == False :
        print("Nod")


            
#===================


def main():
    while True:

        print("=" * 45)
        print("       SMART CAMPUS LOST & FOUND")
        print("=" * 45)

        print("1. Report Lost Item")
        print("2. Report Found Item")
        print("3. View All Items")
        print("4. Search Item")
        print("5. Claim an Item")
        print("6. Update Item")
        print("7. Delete Item")
        print("8. Match Lost & Found Items")
        print("9. View My Reports")
        print("10. Exit")

        print("=" * 45)

        choice = int(input("Enter your Choice:"))

        if choice == 1:
            report_lost_item()

        elif choice == 2:
            report_found_item()

        elif choice == 3:
            display_items()

        elif choice == 4:
            search_item()

        elif choice == 5:
            claim_item()

        elif choice == 6:
            update_item()
        
        elif choice == 7:
            print("Delete Item")
        
        elif choice == 8:
            print("Match Lost & Found Items")
        
        elif choice == 9:
            print("View My Reports")

        elif choice == 10:
            print("Thank you for using Smart Campus Lost & Found!")
            break

        else:
            print("Invalid choice! Please choose between 1 and 10.")


if __name__ == "__main__":
    main()