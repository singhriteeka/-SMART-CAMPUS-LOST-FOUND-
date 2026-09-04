import csv
import os
import random
import tempfile
from datetime import datetime

from match_engine import match_lost_found_items


# ============================================================
# FILES
# ============================================================

LOST_FOUND_FILE = "lost_found.csv"
DELETE_HISTORY_FILE = "delete_history.csv"
MATCH_HISTORY_FILE = "match_history.csv"


# ============================================================
# SCHEMA
# ============================================================

ITEM_FIELDS = [
    "Item ID",
    "Item Name",
    "Category",
    "Description",
    "Color",
    "Brand",
    "Model",
    "Serial Number",
    "Location",
    "Latitude",
    "Longitude",
    "Date Time",
    "Image Path",
    "Identifying Details",
    "Reported By",
    "Status"
]

DELETE_HISTORY_FIELDS = ITEM_FIELDS + [
    "Deleted By",
    "Deleted Date"
]

MATCH_HISTORY_FIELDS = [
    "Match ID",
    "Lost ID",
    "Found ID",
    "Confidence",
    "Match Status",
    "Created Date"
]

ITEM_FIELD_COUNT = len(ITEM_FIELDS)
DELETE_HISTORY_FIELD_COUNT = len(DELETE_HISTORY_FIELDS)
MATCH_HISTORY_FIELD_COUNT = len(MATCH_HISTORY_FIELDS)

VALID_STATUSES = {
    "Lost",
    "Found",
    "Claimed",
    "Resolved"
}


# ============================================================
# COMMON HELPERS
# ============================================================

def current_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def normalize_text(value):
    return str(value).strip()


def confirm_action(message):
    while True:
        answer = input(f"{message} (yes/no): ").strip().lower()

        if answer in {"yes", "no"}:
            return answer == "yes"

        print("Please enter yes or no.")


def safe_int_input(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")


def ensure_csv_file(filename, header):
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.writer(file)
            writer.writerow(header)


def read_csv(filename, expected_fields=None):
    if not os.path.exists(filename):
        return []

    rows = []

    try:
        with open(
            filename,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.reader(file)

            for row in reader:

                if not row:
                    continue

                if expected_fields is not None and len(row) != expected_fields:
                    continue

                rows.append(row)

    except OSError as error:
        print(f"Unable to read {filename}: {error}")

    return rows


def atomic_write_csv(filename, rows, header=None):
    directory = os.path.dirname(os.path.abspath(filename))

    file_descriptor, temporary_file = tempfile.mkstemp(
        dir=directory,
        prefix=".tmp_",
        suffix=".csv"
    )

    try:
        with os.fdopen(
            file_descriptor,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if header is not None:
                writer.writerow(header)

            writer.writerows(rows)

        os.replace(temporary_file, filename)

    except Exception:
        try:
            os.remove(temporary_file)
        except OSError:
            pass

        raise


def ensure_all_files():
    ensure_csv_file(
        LOST_FOUND_FILE,
        ITEM_FIELDS
    )

    ensure_csv_file(
        DELETE_HISTORY_FILE,
        DELETE_HISTORY_FIELDS
    )

    ensure_csv_file(
        MATCH_HISTORY_FILE,
        MATCH_HISTORY_FIELDS
    )


def load_item_rows():
    ensure_csv_file(
        LOST_FOUND_FILE,
        ITEM_FIELDS
    )

    rows = []

    try:
        with open(
            LOST_FOUND_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.reader(file)

            for row in reader:

                if not row:
                    continue

                if row == ITEM_FIELDS:
                    continue

                if len(row) != ITEM_FIELD_COUNT:
                    continue

                if row[15] not in VALID_STATUSES:
                    continue

                rows.append(row)

    except OSError as error:
        print(f"Unable to load items: {error}")

    return rows


def display_item(row):
    print("-" * 60)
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
    print("-" * 60)


# ============================================================
# GENERATE UNIQUE ITEM ID
# ============================================================

def generate_item_id():
    existing_ids = set()

    item_rows = load_item_rows()

    for row in item_rows:
        if row[0].strip():
            existing_ids.add(row[0].strip().upper())

    delete_rows = read_csv(
        DELETE_HISTORY_FILE,
        DELETE_HISTORY_FIELD_COUNT
    )

    for row in delete_rows:

        if row == DELETE_HISTORY_FIELDS:
            continue

        if row[0].strip():
            existing_ids.add(row[0].strip().upper())

    match_rows = read_csv(
        MATCH_HISTORY_FILE,
        MATCH_HISTORY_FIELD_COUNT
    )

    for row in match_rows:

        if row == MATCH_HISTORY_FIELDS:
            continue

        if len(row) >= 3:

            if row[0].strip():
                existing_ids.add(row[0].strip().upper())

            if row[1].strip():
                existing_ids.add(row[1].strip().upper())

            if row[2].strip():
                existing_ids.add(row[2].strip().upper())

    characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

    while True:

        item_id = "".join(
            random.choice(characters)
            for _ in range(6)
        )

        if item_id not in existing_ids:
            return item_id


# ============================================================
# REPORT LOST ITEM
# ============================================================

def report_lost_item():

    print("=" * 60)
    print("                    REPORT LOST ITEM")
    print("=" * 60)

    item_id = generate_item_id()

    item_name = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()
    color = input("Enter color: ").strip()
    brand = input("Enter brand: ").strip()
    model = input("Enter model: ").strip()
    serial_number = input("Enter serial number: ").strip()
    location = input("Enter lost location: ").strip()
    latitude = input("Enter latitude: ").strip()
    longitude = input("Enter longitude: ").strip()

    date_time = current_datetime()

    image_path = input("Enter image path: ").strip()
    identifying_details = input(
        "Enter identifying details: "
    ).strip()

    reported_by = input("Enter your name: ").strip()

    if not item_name or not category or not reported_by:
        print("=" * 60)
        print("Item name, category and reporter name are required.")
        print("Lost item was not reported.")
        print("=" * 60)
        return

    row = [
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
    ]

    rows = load_item_rows()
    rows.append(row)

    try:
        atomic_write_csv(
            LOST_FOUND_FILE,
            rows,
            ITEM_FIELDS
        )

    except OSError as error:
        print("Unable to save lost item.")
        print("Error:", error)
        return

    print("=" * 60)
    print("Lost item reported successfully!")
    print("Item ID :", item_id)
    print("Reported:", date_time)
    print("=" * 60)


# ============================================================
# REPORT FOUND ITEM
# ============================================================

def report_found_item():

    print("=" * 60)
    print("                   REPORT FOUND ITEM")
    print("=" * 60)

    item_id = generate_item_id()

    item_name = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()
    color = input("Enter color: ").strip()
    brand = input("Enter brand: ").strip()
    model = input("Enter model: ").strip()
    serial_number = input("Enter serial number: ").strip()
    location = input("Enter found location: ").strip()
    latitude = input("Enter latitude: ").strip()
    longitude = input("Enter longitude: ").strip()

    date_time = current_datetime()

    image_path = input("Enter image path: ").strip()
    identifying_details = input(
        "Enter identifying details: "
    ).strip()

    reported_by = input("Enter your name: ").strip()

    if not item_name or not category or not reported_by:
        print("=" * 60)
        print("Item name, category and reporter name are required.")
        print("Found item was not reported.")
        print("=" * 60)
        return

    row = [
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
    ]

    rows = load_item_rows()
    rows.append(row)

    try:
        atomic_write_csv(
            LOST_FOUND_FILE,
            rows,
            ITEM_FIELDS
        )

    except OSError as error:
        print("Unable to save found item.")
        print("Error:", error)
        return

    print("=" * 60)
    print("Found item reported successfully!")
    print("Item ID :", item_id)
    print("Reported:", date_time)
    print("=" * 60)


# ============================================================
# VIEW ITEMS
# ============================================================

def display_items():

    while True:

        print("=" * 60)
        print("                       VIEW ITEMS")
        print("=" * 60)

        print("1. Display Lost Items")
        print("2. Display Found Items")
        print("3. Display Claimed Items")
        print("4. Display Resolved Items")
        print("5. Display All Items")
        print("6. Back")

        choice = safe_int_input("Enter your choice: ")

        status_map = {
            1: "Lost",
            2: "Found",
            3: "Claimed",
            4: "Resolved",
            5: "All"
        }

        if choice == 6:
            print("Back to Main Menu")
            return

        if choice not in status_map:
            print("Invalid choice!")
            continue

        status = status_map[choice]
        rows = load_item_rows()

        found = False

        for row in rows:

            if status == "All" or row[15] == status:

                found = True
                display_item(row)

        if not found:

            print("=" * 60)

            if status == "All":
                print("No items found.")
            else:
                print(f"No {status.lower()} items found.")

            print("=" * 60)

        print()


# ============================================================
# SEARCH ITEMS
# ============================================================

def search_item():

    while True:

        print("=" * 60)
        print("                       SEARCH ITEM")
        print("=" * 60)

        print("1. Search Lost Item")
        print("2. Search Found Item")
        print("3. Search Claimed Item")
        print("4. Search Resolved Item")
        print("5. Search All Items by Name")
        print("6. Back")

        choice = safe_int_input("Enter your choice: ")

        if choice == 6:
            print("Back to Main Menu")
            return

        if choice == 1:
            status = "Lost"
            search_value = input("Enter Lost Item ID: ").strip().upper()

        elif choice == 2:
            status = "Found"
            search_value = input("Enter Found Item ID: ").strip().upper()

        elif choice == 3:
            status = "Claimed"
            search_value = input("Enter Claimed Item ID: ").strip().upper()

        elif choice == 4:
            status = "Resolved"
            search_value = input("Enter Resolved Item ID: ").strip().upper()

        elif choice == 5:
            status = "All"
            search_value = input("Enter Item Name: ").strip().lower()

        else:
            print("Invalid choice!")
            continue

        rows = load_item_rows()
        found = False

        for row in rows:

            if status == "All":

                if row[1].strip().lower() == search_value:
                    found = True
                    display_item(row)

            else:

                if (
                    row[0].strip().upper() == search_value
                    and row[15] == status
                ):
                    found = True
                    display_item(row)

        if not found:

            print("=" * 60)
            print("Item not found.")
            print("=" * 60)

        print()


# ============================================================
# CHECK CONFIRMED MATCH RELATIONSHIP
# ============================================================

def confirmed_relationship_exists(lost_id, found_id):

    rows = read_csv(
        MATCH_HISTORY_FILE,
        MATCH_HISTORY_FIELD_COUNT
    )

    for row in rows:

        if row == MATCH_HISTORY_FIELDS:
            continue

        if len(row) < 6:
            continue

        if (
            row[1] == lost_id
            and row[2] == found_id
            and row[4] == "Confirmed"
        ):
            return True

    return False


def lost_item_already_resolved(lost_id):

    rows = load_item_rows()

    for row in rows:

        if row[0] == lost_id and row[15] == "Resolved":
            return True

    return False


def found_item_already_claimed(found_id):

    rows = load_item_rows()

    for row in rows:

        if row[0] == found_id and row[15] == "Claimed":
            return True

    return False


# ============================================================
# GENERATE UNIQUE MATCH ID
# ============================================================

def generate_match_id():

    existing_ids = set()

    rows = read_csv(
        MATCH_HISTORY_FILE,
        MATCH_HISTORY_FIELD_COUNT
    )

    for row in rows:

        if row == MATCH_HISTORY_FIELDS:
            continue

        if len(row) >= 1 and row[0].strip():
            existing_ids.add(row[0].strip().upper())

    characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

    while True:

        match_id = "M" + "".join(
            random.choice(characters)
            for _ in range(7)
        )

        if match_id not in existing_ids:
            return match_id


# ============================================================
# CLAIM ITEM
# ============================================================

def claim_item():

    print("=" * 60)
    print("                       CLAIM ITEM")
    print("=" * 60)

    found_id = input(
        "Enter Found Item ID: "
    ).strip().upper()

    rows = load_item_rows()

    found_item = None

    for row in rows:

        if (
            row[0].strip().upper() == found_id
            and row[15] == "Found"
        ):
            found_item = row
            break

    if found_item is None:

        print("=" * 60)
        print("Found item not found or it is already claimed.")
        print("=" * 60)
        return

    print("\nFOUND ITEM")
    display_item(found_item)

    print("\nSearching for matching Lost reports...")
    print("Please wait...\n")

    try:

        match_results = match_lost_found_items(
            found_item=found_item,
            lost_items=rows
        )

    except Exception as error:

        print("=" * 60)
        print("Unable to perform matching.")
        print("Error:", error)
        print("=" * 60)
        return

    if not match_results:

        print("=" * 60)
        print("No suitable Lost reports were found.")
        print("=" * 60)
        return

    print("=" * 60)
    print("                POSSIBLE MATCHING LOST ITEMS")
    print("=" * 60)

    valid_matches = []

    for index, result in enumerate(
        match_results,
        start=1
    ):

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

        if "signals" in result:

            print("\nMatch Signals:")

            for signal, value in result["signals"].items():

                print(
                    f"  {signal.replace('_', ' ').title():20}: "
                    f"{value:.2f}"
                )

    print("\n" + "-" * 60)

    while True:

        selection = safe_int_input(
            "\nEnter Match Option number "
            "(0 to cancel): "
        )

        if selection == 0:
            print("Claim operation cancelled.")
            return

        if 1 <= selection <= len(valid_matches):
            selected_match = valid_matches[selection - 1]
            break

        print("Invalid selection.")

    lost_item = selected_match["lost_item"]
    confidence = float(selected_match["score"])

    lost_id = lost_item[0]

    if lost_item[15] != "Lost":

        print("=" * 60)
        print("This Lost report is no longer available.")
        print("=" * 60)
        return

    if found_item_already_claimed(found_id):

        print("=" * 60)
        print("This Found item is already claimed.")
        print("=" * 60)
        return

    if lost_item_already_resolved(lost_id):

        print("=" * 60)
        print("This Lost report is already resolved.")
        print("=" * 60)
        return

    if confirmed_relationship_exists(
        lost_id,
        found_id
    ):

        print("=" * 60)
        print("This relationship already exists.")
        print("=" * 60)
        return

    print("\n" + "=" * 60)
    print("                    CLAIM VERIFICATION")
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

    print("\nSystem Match Score:", f"{confidence:.2f}%")

    print("-" * 60)

    confirm = confirm_action(
        "Confirm this Lost report belongs to you"
    )

    if not confirm:

        print("Claim operation cancelled.")
        return

    # Re-read data immediately before writing.
    # This prevents acting on stale status information.
    rows = load_item_rows()

    found_index = None
    lost_index = None

    for index, row in enumerate(rows):

        if (
            row[0] == found_id
            and row[15] == "Found"
        ):
            found_index = index

        if (
            row[0] == lost_id
            and row[15] == "Lost"
        ):
            lost_index = index

    if found_index is None:

        print("=" * 60)
        print("Found item is no longer available.")
        print("=" * 60)
        return

    if lost_index is None:

        print("=" * 60)
        print("Lost report is no longer available.")
        print("=" * 60)
        return

    # Update statuses.
    rows[found_index][15] = "Claimed"
    rows[lost_index][15] = "Resolved"

    try:

        atomic_write_csv(
            LOST_FOUND_FILE,
            rows,
            ITEM_FIELDS
        )

    except OSError as error:

        print("=" * 60)
        print("Unable to update item statuses.")
        print("Error:", error)
        print("=" * 60)
        return

    match_id = generate_match_id()
    created_date = current_datetime()

    match_row = [
        match_id,
        lost_id,
        found_id,
        f"{confidence:.2f}",
        "Confirmed",
        created_date
    ]

    ensure_csv_file(
        MATCH_HISTORY_FILE,
        MATCH_HISTORY_FIELDS
    )

    try:

        with open(
            MATCH_HISTORY_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)
            writer.writerow(match_row)

    except OSError as error:

        print("=" * 60)
        print("WARNING: Item statuses were updated,")
        print("but match history could not be written.")
        print("Error:", error)
        print("=" * 60)
        return

    print("\n" + "=" * 60)
    print("                    CLAIM SUCCESSFUL")
    print("=" * 60)

    print("Match ID      :", match_id)
    print("Lost Item ID  :", lost_id)
    print("Lost Status   : Resolved")
    print("Found Item ID :", found_id)
    print("Found Status  : Claimed")
    print("Match Score   :", f"{confidence:.2f}%")
    print("Claimed At    :", created_date)

    print("=" * 60)


# ============================================================
# UPDATE ITEM
# ============================================================

def update_item():

    while True:

        print("=" * 60)
        print("                       UPDATE ITEM")
        print("=" * 60)

        print("1. Update Lost Item")
        print("2. Update Found Item")
        print("3. Update Claimed Item")
        print("4. Update Resolved Item")
        print("5. Back")

        choice = safe_int_input("Enter your choice: ")

        if choice == 5:
            print("Back to Main Menu")
            return

        status_map = {
            1: "Lost",
            2: "Found",
            3: "Claimed",
            4: "Resolved"
        }

        if choice not in status_map:
            print("Invalid choice!")
            continue

        status = status_map[choice]

        item_id = input(
            "Enter Item ID: "
        ).strip().upper()

        rows = load_item_rows()
        found = False

        for row in rows:

            if (
                row[0].upper() == item_id
                and row[15] == status
            ):

                found = True

                print("\nCurrent Item Details")
                display_item(row)

                if not confirm_action(
                    "Are you sure you want to update this item"
                ):
                    print("Update operation cancelled.")
                    break

                print("\nEnter new details.")
                print("Press Enter to keep the current value.")

                fields = [
                    ("Item Name", 1),
                    ("Category", 2),
                    ("Description", 3),
                    ("Color", 4),
                    ("Brand", 5),
                    ("Model", 6),
                    ("Serial Number", 7),
                    ("Location", 8),
                    ("Latitude", 9),
                    ("Longitude", 10),
                    ("Image Path", 12),
                    ("Identifying Details", 13),
                    ("Reported By", 14)
                ]

                for field_name, index in fields:

                    new_value = input(
                        f"{field_name} [{row[index]}]: "
                    ).strip()

                    if new_value:
                        row[index] = new_value

                # Date/time is controlled by the system.
                row[11] = current_datetime()

                try:

                    atomic_write_csv(
                        LOST_FOUND_FILE,
                        rows,
                        ITEM_FIELDS
                    )

                    print("=" * 60)
                    print("Item updated successfully!")
                    print("=" * 60)

                except OSError as error:

                    print("Unable to update item.")
                    print("Error:", error)

                break

        if not found:

            print("=" * 60)
            print("Item not found.")
            print("=" * 60)

        print()


# ============================================================
# VIEW DELETE HISTORY
# ============================================================

def view_delete_history():

    print("=" * 60)
    print("                    DELETE HISTORY")
    print("=" * 60)

    rows = read_csv(
        DELETE_HISTORY_FILE,
        DELETE_HISTORY_FIELD_COUNT
    )

    found = False

    for row in rows:

        if row == DELETE_HISTORY_FIELDS:
            continue

        found = True

        print("-" * 60)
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
        print("Original Status     :", row[15])
        print("Deleted By          :", row[16])
        print("Deleted Date        :", row[17])
        print("-" * 60)

    if not found:
        print("No deleted items found.")

    print("=" * 60)


# ============================================================
# RESTORE DELETED ITEM
# ============================================================

def restore_item():

    print("=" * 60)
    print("                  RESTORE DELETED ITEM")
    print("=" * 60)

    item_id = input(
        "Enter Deleted Item ID: "
    ).strip().upper()

    rows = read_csv(
        DELETE_HISTORY_FILE,
        DELETE_HISTORY_FIELD_COUNT
    )

    deleted_item = None

    for row in rows:

        if row == DELETE_HISTORY_FIELDS:
            continue

        if row[0].strip().upper() == item_id:
            deleted_item = row
            break

    if deleted_item is None:

        print("=" * 60)
        print("Deleted item not found.")
        print("=" * 60)
        return

    print("\nDeleted Item")
    print("-" * 60)

    item_row = deleted_item[:ITEM_FIELD_COUNT]
    display_item(item_row)

    print("Deleted By   :", deleted_item[16])
    print("Deleted Date :", deleted_item[17])

    if not confirm_action(
        "Are you sure you want to restore this item"
    ):
        print("Restore operation cancelled.")
        return

    active_rows = load_item_rows()

    for row in active_rows:

        if row[0].strip().upper() == item_id:

            print("=" * 60)
            print("An active item with this ID already exists.")
            print("Restore operation cancelled.")
            print("=" * 60)
            return

    restored_row = deleted_item[:ITEM_FIELD_COUNT]

    active_rows.append(restored_row)

    new_history = []

    restored = False

    for row in rows:

        if (
            row == deleted_item
            and not restored
        ):
            restored = True
            continue

        new_history.append(row)

    try:

        atomic_write_csv(
            LOST_FOUND_FILE,
            active_rows,
            ITEM_FIELDS
        )

        atomic_write_csv(
            DELETE_HISTORY_FILE,
            new_history,
            DELETE_HISTORY_FIELDS
        )

    except OSError as error:

        print("=" * 60)
        print("Unable to restore item.")
        print("Error:", error)
        print("=" * 60)
        return

    print("=" * 60)
    print("Item restored successfully!")
    print("=" * 60)


# ============================================================
# DELETE ITEM
# ============================================================

def delete_item():

    while True:

        print("=" * 60)
        print("                       DELETE ITEM")
        print("=" * 60)

        print("1. Delete Lost Item")
        print("2. Delete Found Item")
        print("3. Delete Claimed Item")
        print("4. Delete Resolved Item")
        print("5. Delete All Items")
        print("6. View Delete History")
        print("7. Restore Deleted Item")
        print("8. Back")

        choice = safe_int_input("Enter your choice: ")

        if choice == 8:
            print("Back to Main Menu")
            return

        if choice == 6:
            view_delete_history()
            continue

        if choice == 7:
            restore_item()
            continue

        if choice == 5:
            delete_all_items()
            continue

        status_map = {
            1: "Lost",
            2: "Found",
            3: "Claimed",
            4: "Resolved"
        }

        if choice not in status_map:
            print("Invalid choice!")
            continue

        status = status_map[choice]

        item_id = input(
            "Enter Item ID: "
        ).strip().upper()

        rows = load_item_rows()

        target = None

        for row in rows:

            if (
                row[0].strip().upper() == item_id
                and row[15] == status
            ):
                target = row
                break

        if target is None:

            print("=" * 60)
            print("Item not found.")
            print("=" * 60)
            continue

        # Do not allow deletion of a claimed/resolved relationship
        # without explicit confirmation.
        if status in {"Claimed", "Resolved"}:

            print("\nWARNING:")
            print(
                "This item is part of a completed claim/resolution."
            )

        display_item(target)

        if not confirm_action(
            "Are you sure you want to delete this item"
        ):
            print("Delete operation cancelled.")
            continue

        deleted_by = input(
            "Enter your name: "
        ).strip()

        if not deleted_by:

            print("Deleted By is required.")
            continue

        deleted_date = current_datetime()

        history_rows = read_csv(
            DELETE_HISTORY_FILE,
            DELETE_HISTORY_FIELD_COUNT
        )

        history_rows.append(
            target + [
                deleted_by,
                deleted_date
            ]
        )

        new_rows = [
            row
            for row in rows
            if row is not target
        ]

        try:

            atomic_write_csv(
                DELETE_HISTORY_FILE,
                history_rows,
                DELETE_HISTORY_FIELDS
            )

            atomic_write_csv(
                LOST_FOUND_FILE,
                new_rows,
                ITEM_FIELDS
            )

        except OSError as error:

            print("=" * 60)
            print("Unable to delete item.")
            print("Error:", error)
            print("=" * 60)
            continue

        print("=" * 60)
        print("Item deleted successfully!")
        print("Deleted At:", deleted_date)
        print("=" * 60)


# ============================================================
# DELETE ALL ITEMS
# ============================================================

def delete_all_items():

    rows = load_item_rows()

    if not rows:

        print("=" * 60)
        print("No items found.")
        print("=" * 60)
        return

    print("=" * 60)
    print("WARNING: DELETE ALL ITEMS")
    print("=" * 60)

    print(
        f"This will move {len(rows)} active item(s) "
        "to delete history."
    )

    if not confirm_action(
        "Are you sure you want to delete ALL items"
    ):
        print("Delete operation cancelled.")
        return

    deleted_by = input(
        "Enter your name: "
    ).strip()

    if not deleted_by:

        print("Deleted By is required.")
        return

    deleted_date = current_datetime()

    history_rows = read_csv(
        DELETE_HISTORY_FILE,
        DELETE_HISTORY_FIELD_COUNT
    )

    for row in rows:

        history_rows.append(
            row + [
                deleted_by,
                deleted_date
            ]
        )

    try:

        atomic_write_csv(
            DELETE_HISTORY_FILE,
            history_rows,
            DELETE_HISTORY_FIELDS
        )

        atomic_write_csv(
            LOST_FOUND_FILE,
            [],
            ITEM_FIELDS
        )

    except OSError as error:

        print("=" * 60)
        print("Unable to delete all items.")
        print("Error:", error)
        print("=" * 60)
        return

    print("=" * 60)
    print("All items deleted successfully!")
    print("Deleted At:", deleted_date)
    print("=" * 60)


# ============================================================
# VIEW MY REPORTS
# ============================================================

def view_my_reports():

    print("=" * 60)
    print("                      MY REPORTS")
    print("=" * 60)

    reported_by = input(
        "Enter your name: "
    ).strip().lower()

    if not reported_by:

        print("Name is required.")
        return

    rows = load_item_rows()

    found = False

    for row in rows:

        if row[14].strip().lower() == reported_by:

            found = True
            display_item(row)

    if not found:

        print("=" * 60)
        print("No reports found for this name.")
        print("=" * 60)

    print()


# ============================================================
# VIEW MATCH HISTORY
# ============================================================

def view_match_history():

    print("=" * 60)
    print("                     MATCH HISTORY")
    print("=" * 60)

    rows = read_csv(
        MATCH_HISTORY_FILE,
        MATCH_HISTORY_FIELD_COUNT
    )

    found = False

    for row in rows:

        if row == MATCH_HISTORY_FIELDS:
            continue

        found = True

        print("-" * 60)
        print("Match ID     :", row[0])
        print("Lost ID      :", row[1])
        print("Found ID     :", row[2])
        print("Confidence   :", row[3] + "%")
        print("Match Status :", row[4])
        print("Created Date :", row[5])
        print("-" * 60)

    if not found:
        print("No match history found.")

    print("=" * 60)


# ============================================================
# MATCH LOST AND FOUND ITEMS
# ============================================================

def show_matches():

    print("=" * 60)
    print("                 MATCH LOST & FOUND")
    print("=" * 60)

    rows = load_item_rows()

    found_items = [
        row
        for row in rows
        if row[15] == "Found"
    ]

    if not found_items:

        print("No Found items available for matching.")
        return

    for found_item in found_items:

        print("\n" + "=" * 60)
        print("FOUND ITEM")
        print("=" * 60)

        display_item(found_item)

        try:

            results = match_lost_found_items(
                found_item=found_item,
                lost_items=rows
            )

        except Exception as error:

            print("Matching failed:", error)
            continue

        if not results:

            print("No suitable Lost matches found.")
            continue

        print("\nPossible matches:")

        for index, result in enumerate(
            results,
            start=1
        ):

            lost_item = result["lost_item"]

            print(
                f"{index}. "
                f"Lost ID={lost_item[0]} | "
                f"Name={lost_item[1]} | "
                f"Score={result['score']:.2f}% | "
                f"Level={result['match_level']}"
            )

    print("\n" + "=" * 60)


# ============================================================
# DATA INTEGRITY CHECK
# ============================================================

def data_integrity_check():

    print("=" * 60)
    print("                    DATA INTEGRITY CHECK")
    print("=" * 60)

    rows = load_item_rows()

    ids = set()
    duplicate_ids = set()

    invalid_statuses = set()

    for row in rows:

        item_id = row[0].strip().upper()

        if item_id in ids:
            duplicate_ids.add(item_id)

        ids.add(item_id)

        if row[15] not in VALID_STATUSES:
            invalid_statuses.add(row[15])

    print("Active records :", len(rows))
    print("Unique IDs     :", len(ids))

    if duplicate_ids:

        print("\nDuplicate IDs:")
        for item_id in sorted(duplicate_ids):
            print(" ", item_id)

    else:
        print("Duplicate IDs  : None")

    if invalid_statuses:

        print("\nInvalid statuses:")
        for status in sorted(invalid_statuses):
            print(" ", status)

    else:

        print("Invalid status : None")

    match_rows = read_csv(
        MATCH_HISTORY_FILE,
        MATCH_HISTORY_FIELD_COUNT
    )

    print("Match records  :", len(match_rows))

    print("=" * 60)


# ============================================================
# MAIN MENU
# ============================================================

def main():

    ensure_all_files()

    while True:

        print("\n" + "=" * 60)
        print("             SMART CAMPUS LOST & FOUND")
        print("=" * 60)

        print("1.  Report Lost Item")
        print("2.  Report Found Item")
        print("3.  View Items")
        print("4.  Search Item")
        print("5.  Claim an Item")
        print("6.  Update Item")
        print("7.  Delete Item")
        print("8.  Match Lost & Found Items")
        print("9.  View My Reports")
        print("10. View Match History")
        print("11. Data Integrity Check")
        print("12. Exit")

        print("=" * 60)

        choice = safe_int_input(
            "Enter your choice: "
        )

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
            show_matches()

        elif choice == 9:
            view_my_reports()

        elif choice == 10:
            view_match_history()

        elif choice == 11:
            data_integrity_check()

        elif choice == 12:

            print(
                "\nThank you for using "
                "Smart Campus Lost & Found!"
            )

            break

        else:

            print(
                "Invalid choice! "
                "Please choose between 1 and 12."
            )


if __name__ == "__main__":
    main()