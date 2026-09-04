import csv
import random
from match_engine import match_lost_found_items

#====================Generate Item ID===========================
def generate_item_id():

    while True:

        item_id = ""

        for i in range(6):

            characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            item_id = item_id + random.choice(characters)

        found = False

        fp = open("lost_found.csv", "r", newline="")
        csr = csv.reader(fp)

        for row in csr:

            if row[0] == item_id:
                found = True

        fp.close()

        fp = open("delete_history.csv", "r", newline="")
        csr = csv.reader(fp)

        for row in csr:

            if row[0] == item_id:
                found = True

        fp.close()

        if found == False:
            return item_id
#===============Lost Items======================================
def report_lost_item():

    print("=" * 45)
    print("          REPORT LOST ITEM")
    print("=" * 45)

    item_id = generate_item_id()

    item_name = input("Enter item name: ")
    category = input("Enter category: ")
    description = input("Enter description: ")
    color = input("Enter color: ")
    brand = input("Enter brand: ")
    model = input("Enter model: ")
    serial_number = input("Enter serial number: ")
    location = input("Enter lost location: ")
    latitude = input("Enter latitude: ")
    longitude = input("Enter longitude: ")
    date_time = input("Enter lost date and time: ")
    image_path = input("Enter image path: ")
    identifying_details = input("Enter identifying details: ")
    reported_by = input("Enter your name: ")

    fp = open("lost_found_new.csv", "a", newline="")
    csw = csv.writer(fp)

    csw.writerow([
        item_id,
        item_name,
        category,
        description,
        color,
        brand,
        model,
        serial_number,
        location,
        latitude,
        longitude,
        date_time,
        image_path,
        identifying_details,
        reported_by,
        "Lost"
    ])

    fp.close()

    print("=" * 45)
    print("Lost item reported successfully!")
    print("Item ID:", item_id)
    print("=" * 45)

#=======================Found Items============================
def report_found_item():

    print("=" * 45)
    print("          REPORT FOUND ITEM")
    print("=" * 45)

    item_id = generate_item_id()

    item_name = input("Enter item name: ")
    category = input("Enter category: ")
    description = input("Enter description: ")
    color = input("Enter color: ")
    brand = input("Enter brand: ")
    model = input("Enter model: ")
    serial_number = input("Enter serial number: ")
    location = input("Enter found location: ")
    latitude = input("Enter latitude: ")
    longitude = input("Enter longitude: ")
    date_time = input("Enter found date and time: ")
    image_path = input("Enter image path: ")
    identifying_details = input("Enter identifying details: ")
    reported_by = input("Enter your name: ")

    fp = open("lost_found_new.csv", "a", newline="")
    csw = csv.writer(fp)

    csw.writerow([
        item_id,
        item_name,
        category,
        description,
        color,
        brand,
        model,
        serial_number,
        location,
        latitude,
        longitude,
        date_time,
        image_path,
        identifying_details,
        reported_by,
        "Found"
    ])

    fp.close()

    print("=" * 45)
    print("Found item reported successfully!")
    print("Item ID:", item_id)
    print("=" * 45)

#====================View/Display Items========================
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

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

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

            if len(row) < 16:
                continue

            if status == "All" or row[15] == status:

                found = True

                print("-" * 55)
                print("Item ID            :", row[0])
                print("Item Name          :", row[1])
                print("Category           :", row[2])
                print("Description        :", row[3])
                print("Color              :", row[4])
                print("Brand              :", row[5])
                print("Model              :", row[6])
                print("Serial Number      :", row[7])
                print("Location           :", row[8])
                print("Latitude           :", row[9])
                print("Longitude          :", row[10])
                print("Date & Time        :", row[11])
                print("Image Path         :", row[12])
                print("Identifying Details:", row[13])
                print("Reported By        :", row[14])
                print("Status             :", row[15])
                print("-" * 55)

        fp.close()

        if found == False:

            print("=" * 45)

            if status == "Lost":
                print("No lost items found.")

            elif status == "Found":
                print("No found items found.")

            elif status == "Claimed":
                print("No claimed items found.")

            else:
                print("No items found.")

            print("=" * 45)

        print()

#====================Search Items=============================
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

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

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

            if len(row) < 16:
                continue

            if status == "Lost" and row[0] == search_value and row[15] == "Lost":
                found = True

            elif status == "Found" and row[0] == search_value and row[15] == "Found":
                found = True

            elif status == "Claimed" and row[0] == search_value and row[15] == "Claimed":
                found = True

            elif status == "All" and row[1].lower() == search_value.lower():
                found = True

            else:
                continue

            print("-" * 55)
            print("Item ID            :", row[0])
            print("Item Name          :", row[1])
            print("Category           :", row[2])
            print("Description        :", row[3])
            print("Color              :", row[4])
            print("Brand              :", row[5])
            print("Model              :", row[6])
            print("Serial Number      :", row[7])
            print("Location           :", row[8])
            print("Latitude           :", row[9])
            print("Longitude          :", row[10])
            print("Date & Time        :", row[11])
            print("Image Path         :", row[12])
            print("Identifying Details:", row[13])
            print("Reported By        :", row[14])
            print("Status             :", row[15])
            print("-" * 55)

        fp.close()

        if found == False:

            print("=" * 45)
            print("Item not found.")
            print("=" * 45)

        print()

#========================Claim Items==========================
#======================== Claim Items ==========================

def claim_item():

    print("=" * 60)
    print("                    CLAIM ITEM")
    print("=" * 60)

    found_id = input("Enter Found Item ID: ").strip().upper()

    #================ Load Items =================

    fp = open("lost_found.csv", "r", newline="")
    csr = csv.reader(fp)

    rows = []

    for row in csr:

        if len(row) >= 16:
            rows.append(row)

    fp.close()

    #================ Find Found Item =================

    found_item = None

    for row in rows:

        if row[0] == found_id and row[15] == "Found":
            found_item = row
            break

    if found_item is None:

        print("=" * 60)
        print("Found item not found or it is already claimed.")
        print("=" * 60)
        return

    #================ Display Found Item =================

    print("\n" + "-" * 60)
    print("FOUND ITEM")
    print("-" * 60)

    print("Item ID            :", found_item[0])
    print("Item Name          :", found_item[1])
    print("Category           :", found_item[2])
    print("Description        :", found_item[3])
    print("Color              :", found_item[4])
    print("Brand              :", found_item[5])
    print("Model              :", found_item[6])
    print("Location           :", found_item[8])
    print("Date & Time        :", found_item[11])
    print("Identifying Details:", found_item[13])

    print("-" * 60)

    #================ Find Matching Lost Items =================

    print("\nSearching for matching Lost reports...")
    print("Please wait...\n")

    try:

        match_results = match_lost_found_items(
            found_item=found_item,
            lost_items=rows
        )

    except TypeError:

        print("=" * 60)
        print("Matching engine interface needs to be updated.")
        print("The claim system expects match_lost_found_items()")
        print("to return ranked Lost item matches.")
        print("=" * 60)
        return

    #================ Validate Match Results =================

    if not match_results:

        print("=" * 60)
        print("No suitable Lost reports were found.")
        print("=" * 60)
        return

    #================ Display Ranked Matches =================

    print("=" * 60)
    print("             POSSIBLE MATCHING LOST ITEMS")
    print("=" * 60)

    valid_matches = []

    for index, result in enumerate(match_results, start=1):

        lost_item = result["lost_item"]
        score = result["score"]
        match_level = result["match_level"]

        valid_matches.append(result)

        print("\n" + "-" * 60)
        print("Match Option :", index)
        print("Match Score  :", f"{score:.2f}%")
        print("Match Level  :", match_level)

        print("Lost ID      :", lost_item[0])
        print("Item Name    :", lost_item[1])
        print("Category     :", lost_item[2])
        print("Description  :", lost_item[3])
        print("Color        :", lost_item[4])
        print("Brand        :", lost_item[5])
        print("Model        :", lost_item[6])
        print("Location     :", lost_item[8])
        print("Date & Time  :", lost_item[11])

    print("\n" + "-" * 60)

    #================ Select Match =================

    while True:

        try:

            selection = int(
                input(
                    "\nEnter the Match Option number "
                    "(0 to cancel): "
                )
            )

        except ValueError:

            print("Please enter a valid number.")
            continue

        if selection == 0:

            print("Claim operation cancelled.")
            return

        if 1 <= selection <= len(valid_matches):

            selected_match = valid_matches[selection]
            break

        print("Invalid selection. Please choose a displayed option.")

    #================ Get Selected Lost Item =================

    lost_item = selected_match["lost_item"]
    confidence = selected_match["score"]

    lost_id = lost_item[0]

    #================ Display Final Verification =================

    print("\n" + "=" * 60)
    print("              CLAIM VERIFICATION")
    print("=" * 60)

    print("\nFOUND ITEM")
    print("-" * 60)

    print("Found ID :", found_item[0])
    print("Name     :", found_item[1])
    print("Category :", found_item[2])

    print("\nMATCHING LOST ITEM")
    print("-" * 60)

    print("Lost ID  :", lost_item[0])
    print("Name     :", lost_item[1])
    print("Category :", lost_item[2])

    print("\nSystem Match Confidence:", f"{confidence:.2f}%")

    print("-" * 60)

    #================ Claim Confirmation =================

    confirm = input(
        "\nConfirm that this Lost report belongs to you "
        "(yes/no): "
    ).strip().lower()

    if confirm != "yes":

        print("\nClaim operation cancelled.")
        return

    #================ Prevent Duplicate Relationship =================

    try:

        hp = open("match_history.csv", "r", newline="")
        hcsr = csv.reader(hp)

        for match_row in hcsr:

            if len(match_row) >= 6:

                existing_lost_id = match_row[1]
                existing_found_id = match_row[2]
                match_status = match_row[4]

                if (
                    existing_found_id == found_id
                    and match_status == "Confirmed"
                ):

                    hp.close()

                    print("=" * 60)
                    print("This Found item already has a confirmed claim.")
                    print("=" * 60)

                    return

                if (
                    existing_lost_id == lost_id
                    and match_status == "Confirmed"
                ):

                    hp.close()

                    print("=" * 60)
                    print("This Lost report already has a confirmed match.")
                    print("=" * 60)

                    return

        hp.close()

    except FileNotFoundError:

        pass

    #================ Update Status =================

    for row in rows:

        if row[0] == found_id:

            row[15] = "Claimed"

        elif row[0] == lost_id:

            row[15] = "Resolved"

    #================ Save Updated Items =================

    fp = open("lost_found.csv", "w", newline="")
    csw = csv.writer(fp)

    csw.writerows(rows)

    fp.close()

    #================ Generate Match ID =================

    match_id = generate_item_id()

    #================ Automatic Date & Time =================

    from datetime import datetime

    created_date = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    #================ Save Match History =================

    hp = open("match_history.csv", "a", newline="")
    hsw = csv.writer(hp)

    hsw.writerow([
        match_id,
        lost_id,
        found_id,
        f"{confidence:.2f}",
        "Confirmed",
        created_date
    ])

    hp.close()

    #================ Success =================

    print("\n" + "=" * 60)
    print("             CLAIM SUCCESSFUL")
    print("=" * 60)

    print("Match ID       :", match_id)
    print("Lost Item ID   :", lost_id)
    print("Lost Status    : Resolved")
    print("Found Item ID  :", found_id)
    print("Found Status   : Claimed")
    print("Confidence     :", f"{confidence:.2f}%")
    print("Claimed At     :", created_date)

    print("=" * 60)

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

    fp = open("delete_history.csv", "r", newline="")
    csr = csv.reader(fp)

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

    if found == False:
        print("No deleted items found.")

    print("=" * 45)

#====================Restore Deleted Item===========================
def restore_item():

    print("=" * 45)
    print("          RESTORE DELETED ITEM")
    print("=" * 45)

    item_id = input("Enter Deleted Item ID: ")

    fp = open("delete_history.csv", "r", newline="")
    csr = csv.reader(fp)

    rows = []
    found = False

    for row in csr:

        if row[0] == item_id:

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

        rows.append(row)

    fp.close()

    if found == False:

        print("=" * 45)
        print("Deleted item not found.")
        print("=" * 45)
        print()
        return

    status = input("Enter Deleted Item Status: ")

    fp = open("delete_history.csv", "r", newline="")
    csr = csv.reader(fp)

    new_rows = []
    restored = False

    for row in csr:

        if row[0] == item_id and row[5].lower() == status.lower() and restored == False:

            restored = True

            print("-" * 45)
            print("Selected Item")
            print("-" * 45)

            print("Item ID      :", row[0])
            print("Item Name    :", row[1])
            print("Category     :", row[2])
            print("Location     :", row[3])
            print("Date         :", row[4])
            print("Status       :", row[5])
            print("Reported By  :", row[6])

            print("-" * 45)

            confirm = input(
                "Are you sure you want to Restore this item? (yes/no): "
            )

            if confirm.lower() == "yes":

                hp = open("lost_found.csv", "a", newline="")
                hsw = csv.writer(hp)

                hsw.writerow([
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    row[5],
                    row[6]
                ])

                hp.close()

                print("=" * 45)
                print("Item restored successfully!")
                print("=" * 45)

            else:

                new_rows.append(row)

                print("Restore operation cancelled.")

        else:

            new_rows.append(row)

    fp.close()

    if restored == False:

        print("=" * 45)
        print("Deleted item with this status not found.")
        print("=" * 45)

    else:

        fp = open("delete_history.csv", "w", newline="")
        csw = csv.writer(fp)

        csw.writerows(new_rows)

        fp.close()

    print()

#====================Delete Item===========================
def delete_item():

    while True:

        print("=" * 45)
        print("              DELETE ITEM")
        print("=" * 45)

        print("1. Delete Lost Item")
        print("2. Delete Found Item")
        print("3. Delete Claimed Item")
        print("4. Delete All Items")
        print("5. View Delete History")
        print("6. Restore Deleted Item")
        print("7. Back")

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

            status = "All"
            item_id = ""

        elif choice == 5:

            view_delete_history()
            continue

        elif choice == 6:

            restore_item()
            continue

        elif choice == 7:

            print("Back to Main Menu")
            return

        else:

            print("Invalid choice!")
            continue


        #================ Delete All Items =================

        if status == "All":

            confirm = input(
                "Are you sure you want to Delete All Item ? (yes/no): "
            )

            if confirm.lower() == "yes":

                deleted_by = input("Enter your name: ")
                deleted_date = input("Enter delete date: ")

                fp = open("lost_found.csv", "r", newline="")
                csr = csv.reader(fp)

                hp = open("delete_history.csv", "a", newline="")
                hsw = csv.writer(hp)

                rows = []
                found = False

                for row in csr:

                    hsw.writerow(row + [deleted_by, deleted_date])
                    found = True

                fp.close()
                hp.close()

                # Empty the active file
                fp = open("lost_found.csv", "w", newline="")
                csw = csv.writer(fp)

                csw.writerows(rows)

                fp.close()

                if found == True:

                    print("=" * 45)
                    print("All items deleted successfully!")
                    print("=" * 45)

                else:

                    print("=" * 45)
                    print("No items found.")
                    print("=" * 45)

            else:

                print("Delete operation cancelled.")

            print()
            continue


        #================ Delete Single Item =================

        fp = open("lost_found.csv", "r", newline="")
        csr = csv.reader(fp)

        rows = []
        found = False

        for row in csr:

            if row[0] == item_id and row[5] == status:

                found = True

                print("-" * 45)
                print("Item Details")
                print("-" * 45)

                print("Item ID      :", row[0])
                print("Item Name    :", row[1])
                print("Category     :", row[2])
                print("Location     :", row[3])
                print("Date         :", row[4])
                print("Status       :", row[5])
                print("Reported By  :", row[6])

                print("-" * 45)

                confirm = input(
                    "Are you sure you want to Delete the item? (yes/no): "
                )

                if confirm.lower() == "yes":

                    deleted_by = input("Enter your name: ")
                    deleted_date = input("Enter delete date: ")

                    hp = open("delete_history.csv", "a", newline="")
                    hsw = csv.writer(hp)

                    hsw.writerow(row + [deleted_by, deleted_date])

                    hp.close()

                    print("=" * 45)
                    print("Item deleted successfully!")
                    print("=" * 45)

                else:

                    rows.append(row)

                    print("Delete operation cancelled.")

            else:

                rows.append(row)

        fp.close()


        #================ Rewrite Active File =================

        fp = open("lost_found.csv", "w", newline="")
        csw = csv.writer(fp)

        csw.writerows(rows)

        fp.close()


        if found == False:

            print("=" * 45)
            print("Item not found.")
            print("=" * 45)

        print()

#================View Reportes ===========================
def view_my_reports():

    print("=" * 45)
    print("             MY REPORTS")
    print("=" * 45)

    reported_by = input("Enter your name: ")

    fp = open("lost_found.csv", "r", newline="")
    csr = csv.reader(fp)

    found = False

    for row in csr:

        if row[6].lower() == reported_by.lower():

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
        print("No reports found for this name.")
        print("=" * 45)

    print()

             
#============================ Main () ==============================
#==================================================================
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
            delete_item()
        
        elif choice == 8:
            match_lost_found_items()
        
        elif choice == 9:
            view_my_reports()

        elif choice == 10:
            print("Thank you for using Smart Campus Lost & Found!")
            break

        else:
            print("Invalid choice! Please choose between 1 and 10.")


if __name__ == "__main__":
    main()