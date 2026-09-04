import csv
import os
import shutil
from datetime import datetime


OLD_LOST_FOUND_FILE = "lost_found.csv"
OLD_DELETE_HISTORY_FILE = "delete_history.csv"

NEW_LOST_FOUND_FILE = "lost_found_migrated.csv"
NEW_DELETE_HISTORY_FILE = "delete_history_migrated.csv"


LOST_FOUND_FIELDS = [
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


DELETE_HISTORY_FIELDS = [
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
    "Status",
    "Deleted By",
    "Deleted Date"
]


# ============================================================
# BACKUP FILE
# ============================================================

def create_backup(file_name):

    if not os.path.exists(file_name):
        return None

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    backup_name = (
        file_name
        + ".backup_"
        + timestamp
    )

    shutil.copy2(
        file_name,
        backup_name
    )

    return backup_name


# ============================================================
# MIGRATE LOST/FOUND DATA
# ============================================================

def migrate_lost_found():

    if not os.path.exists(OLD_LOST_FOUND_FILE):

        print("lost_found.csv does not exist.")

        return False

    backup_file = create_backup(
        OLD_LOST_FOUND_FILE
    )

    print()
    print("Backup created:")
    print(backup_file)

    fp = open(
        OLD_LOST_FOUND_FILE,
        "r",
        newline="",
        encoding="utf-8"
    )

    csr = csv.reader(fp)

    rows = []

    for row in csr:

        if not row:
            continue

        # Skip an existing header
        if row[0].strip().lower() == "item id":
            continue

        # Ignore malformed records
        if len(row) < 7:
            print(
                "Skipped invalid record:",
                row
            )
            continue

        new_row = [
            row[0],       # Item ID
            row[1],       # Item Name
            row[2],       # Category
            "",           # Description
            "",           # Color
            "",           # Brand
            "",           # Model
            "",           # Serial Number
            row[3],       # Location
            "",           # Latitude
            "",           # Longitude
            row[4],       # Date Time
            "",           # Image Path
            "",           # Identifying Details
            row[6],       # Reported By
            row[5]        # Status
        ]

        rows.append(new_row)

    fp.close()

    # Write new migrated file
    fp = open(
        NEW_LOST_FOUND_FILE,
        "w",
        newline="",
        encoding="utf-8"
    )

    csw = csv.writer(fp)

    csw.writerow(LOST_FOUND_FIELDS)

    for row in rows:
        csw.writerow(row)

    fp.close()

    print()
    print("=" * 60)
    print("LOST/FOUND MIGRATION COMPLETE")
    print("=" * 60)
    print("Original records :", len(rows))
    print("New file         :", NEW_LOST_FOUND_FILE)
    print("Backup           :", backup_file)
    print("=" * 60)

    return True


# ============================================================
# MIGRATE DELETE HISTORY
# ============================================================

def migrate_delete_history():

    if not os.path.exists(OLD_DELETE_HISTORY_FILE):

        print()
        print("delete_history.csv does not exist.")

        return False

    backup_file = create_backup(
        OLD_DELETE_HISTORY_FILE
    )

    print()
    print("Backup created:")
    print(backup_file)

    fp = open(
        OLD_DELETE_HISTORY_FILE,
        "r",
        newline="",
        encoding="utf-8"
    )

    csr = csv.reader(fp)

    rows = []

    for row in csr:

        if not row:
            continue

        # Skip header
        if row[0].strip().lower() == "item id":
            continue

        # Old delete history requires 9 fields
        if len(row) < 9:
            print(
                "Skipped invalid delete-history record:",
                row
            )
            continue

        new_row = [
            row[0],       # Item ID
            row[1],       # Item Name
            row[2],       # Category
            "",           # Description
            "",           # Color
            "",           # Brand
            "",           # Model
            "",           # Serial Number
            row[3],       # Location
            "",           # Latitude
            "",           # Longitude
            row[4],       # Date Time
            "",           # Image Path
            "",           # Identifying Details
            row[6],       # Reported By
            row[5],       # Status
            row[7],       # Deleted By
            row[8]        # Deleted Date
        ]

        rows.append(new_row)

    fp.close()

    fp = open(
        NEW_DELETE_HISTORY_FILE,
        "w",
        newline="",
        encoding="utf-8"
    )

    csw = csv.writer(fp)

    csw.writerow(DELETE_HISTORY_FIELDS)

    for row in rows:
        csw.writerow(row)

    fp.close()

    print()
    print("=" * 60)
    print("DELETE HISTORY MIGRATION COMPLETE")
    print("=" * 60)
    print("Original records :", len(rows))
    print("New file         :", NEW_DELETE_HISTORY_FILE)
    print("Backup           :", backup_file)
    print("=" * 60)

    return True


# ============================================================
# MAIN MIGRATION
# ============================================================

def main():

    print("=" * 60)
    print("       SMART CAMPUS LOST & FOUND")
    print("              DATA MIGRATION")
    print("=" * 60)

    print()
    print("This migration will:")
    print("1. Read your existing CSV files.")
    print("2. Create backups.")
    print("3. Preserve existing records.")
    print("4. Add the new fields.")
    print("5. Create separate migrated files.")
    print()
    print("Your original files will NOT be overwritten.")
    print()

    confirm = input(
        "Start migration? (yes/no): "
    ).strip().lower()

    if confirm != "yes":

        print("Migration cancelled.")

        return

    lost_success = migrate_lost_found()

    delete_success = migrate_delete_history()

    print()
    print("=" * 60)
    print("MIGRATION SUMMARY")
    print("=" * 60)

    if lost_success:
        print("lost_found.csv       : SUCCESS")
    else:
        print("lost_found.csv       : NOT MIGRATED")

    if delete_success:
        print("delete_history.csv   : SUCCESS")
    else:
        print("delete_history.csv   : NOT MIGRATED")

    print("=" * 60)

    if lost_success:

        print()
        print("Next step:")
        print(
            "Rename lost_found_migrated.csv "
            "to lost_found.csv AFTER verification."
        )

    if delete_success:

        print(
            "Rename delete_history_migrated.csv "
            "to delete_history.csv AFTER verification."
        )


if __name__ == "__main__":
    main()