import csv
from collections import Counter

LOST_FOUND_FILE = "lost_found_migrated.csv"
DELETE_HISTORY_FILE = "delete_history_migrated.csv"

LOST_FOUND_FIELDS = 16
DELETE_HISTORY_FIELDS = 18


def verify_lost_found():
    print("\n" + "=" * 60)
    print("VERIFYING LOST/FOUND DATA")
    print("=" * 60)

    with open(LOST_FOUND_FILE, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    if not rows:
        print("ERROR: lost_found_migrated.csv is empty.")
        return False

    header = rows[0]
    records = rows[1:]

    print(f"Total records : {len(records)}")
    print(f"Columns       : {len(header)}")

    if len(header) != LOST_FOUND_FIELDS:
        print("ERROR: Header does not contain 16 fields.")
        return False

    invalid_rows = []

    for line_number, row in enumerate(records, start=2):
        if len(row) != LOST_FOUND_FIELDS:
            invalid_rows.append((line_number, len(row)))

    if invalid_rows:
        print("\nERROR: Invalid column count:")
        for line_number, column_count in invalid_rows:
            print(
                f"Line {line_number}: "
                f"{column_count} columns instead of {LOST_FOUND_FIELDS}"
            )
        return False

    print("Column structure : OK")

    item_ids = [row[0].strip() for row in records]
    duplicate_ids = [
        item_id
        for item_id, count in Counter(item_ids).items()
        if item_id and count > 1
    ]

    if duplicate_ids:
        print("\nWARNING: Duplicate Item IDs found:")
        for item_id in duplicate_ids:
            print(f"  {item_id}")
    else:
        print("Duplicate IDs   : None")

    print("\nRecords:")
    for row in records:
        print(
            f"  ID={row[0]} | "
            f"Name={row[1]} | "
            f"Status={row[15]} | "
            f"Reported By={row[14]}"
        )

    return True


def verify_delete_history():
    print("\n" + "=" * 60)
    print("VERIFYING DELETE HISTORY")
    print("=" * 60)

    with open(
        DELETE_HISTORY_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:
        rows = list(csv.reader(file))

    if not rows:
        print("ERROR: delete_history_migrated.csv is empty.")
        return False

    header = rows[0]
    records = rows[1:]

    print(f"Total records : {len(records)}")
    print(f"Columns       : {len(header)}")

    if len(header) != DELETE_HISTORY_FIELDS:
        print("ERROR: Header does not contain 18 fields.")
        return False

    invalid_rows = []

    for line_number, row in enumerate(records, start=2):
        if len(row) != DELETE_HISTORY_FIELDS:
            invalid_rows.append((line_number, len(row)))

    if invalid_rows:
        print("\nERROR: Invalid column count:")
        for line_number, column_count in invalid_rows:
            print(
                f"Line {line_number}: "
                f"{column_count} columns instead of {DELETE_HISTORY_FIELDS}"
            )
        return False

    print("Column structure : OK")

    return True


def main():
    print("=" * 60)
    print("SMART CAMPUS LOST & FOUND")
    print("MIGRATION VERIFICATION")
    print("=" * 60)

    lost_found_ok = verify_lost_found()
    delete_history_ok = verify_delete_history()

    print("\n" + "=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)

    print(
        f"lost_found_migrated.csv       : "
        f"{'PASS' if lost_found_ok else 'FAIL'}"
    )

    print(
        f"delete_history_migrated.csv   : "
        f"{'PASS' if delete_history_ok else 'FAIL'}"
    )

    if lost_found_ok and delete_history_ok:
        print("\nMigration structure verification PASSED.")
        print("No files were modified.")
    else:
        print("\nMigration verification FAILED.")
        print("Do not activate the migrated files.")


if __name__ == "__main__":
    main()