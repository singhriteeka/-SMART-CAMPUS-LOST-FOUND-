import csv
import math
import re
from difflib import SequenceMatcher
from datetime import datetime


LOST_FOUND_FILE = "lost_found.csv"
MATCH_HISTORY_FILE = "match_history.csv"


# ============================================================
# FIELD POSITIONS
# ============================================================

ITEM_ID = 0
ITEM_NAME = 1
CATEGORY = 2
DESCRIPTION = 3
COLOR = 4
BRAND = 5
MODEL = 6
SERIAL_NUMBER = 7
LOCATION = 8
LATITUDE = 9
LONGITUDE = 10
DATE_TIME = 11
IMAGE_PATH = 12
IDENTIFYING_DETAILS = 13
REPORTED_BY = 14
STATUS = 15


# ============================================================
# MATCHING CONFIGURATION
# ============================================================

MATCH_WEIGHTS = {
    "name": 20,
    "category": 8,
    "description": 12,
    "color": 8,
    "brand": 10,
    "model": 10,
    "serial_number": 20,
    "location": 4,
    "date_time": 4,
    "image": 2,
    "identifying_details": 2
}

MINIMUM_MATCH_SCORE = 40.0
MAX_RESULTS = 10


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(value):

    if value is None:
        return ""

    value = str(value).strip().lower()

    value = re.sub(r"[^a-z0-9\s]", " ", value)

    value = re.sub(r"\s+", " ", value)

    return value


# ============================================================
# TEXT SIMILARITY
# ============================================================

def text_similarity(first_value, second_value):

    first_value = normalize_text(first_value)
    second_value = normalize_text(second_value)

    if not first_value or not second_value:
        return 0.0

    if first_value == second_value:
        return 1.0

    sequence_score = SequenceMatcher(
        None,
        first_value,
        second_value
    ).ratio()

    first_words = set(first_value.split())
    second_words = set(second_value.split())

    if first_words and second_words:

        common_words = first_words.intersection(second_words)

        word_score = (
            2 * len(common_words)
            / (len(first_words) + len(second_words))
        )

    else:
        word_score = 0.0

    return max(sequence_score, word_score)


# ============================================================
# ITEM NAME SIMILARITY
# ============================================================

def item_name_similarity(lost_item, found_item):

    return text_similarity(
        lost_item[ITEM_NAME],
        found_item[ITEM_NAME]
    )


# ============================================================
# CATEGORY SIMILARITY
# ============================================================

def category_similarity(lost_item, found_item):

    lost_category = normalize_text(lost_item[CATEGORY])
    found_category = normalize_text(found_item[CATEGORY])

    if not lost_category or not found_category:
        return 0.0

    if lost_category == found_category:
        return 1.0

    return text_similarity(
        lost_category,
        found_category
    )


# ============================================================
# DESCRIPTION SIMILARITY
# ============================================================

def description_similarity(lost_item, found_item):

    return text_similarity(
        lost_item[DESCRIPTION],
        found_item[DESCRIPTION]
    )


# ============================================================
# COLOR SIMILARITY
# ============================================================

def color_similarity(lost_item, found_item):

    return text_similarity(
        lost_item[COLOR],
        found_item[COLOR]
    )


# ============================================================
# BRAND SIMILARITY
# ============================================================

def brand_similarity(lost_item, found_item):

    return text_similarity(
        lost_item[BRAND],
        found_item[BRAND]
    )


# ============================================================
# MODEL SIMILARITY
# ============================================================

def model_similarity(lost_item, found_item):

    return text_similarity(
        lost_item[MODEL],
        found_item[MODEL]
    )


# ============================================================
# SERIAL NUMBER MATCHING
# ============================================================

def serial_number_similarity(lost_item, found_item):

    lost_serial = normalize_text(
        lost_item[SERIAL_NUMBER]
    )

    found_serial = normalize_text(
        found_item[SERIAL_NUMBER]
    )

    if not lost_serial or not found_serial:
        return 0.0

    if lost_serial == found_serial:
        return 1.0

    return text_similarity(
        lost_serial,
        found_serial
    )


# ============================================================
# LOCATION DISTANCE
# ============================================================

def calculate_distance_km(
    latitude_1,
    longitude_1,
    latitude_2,
    longitude_2
):

    try:

        latitude_1 = float(latitude_1)
        longitude_1 = float(longitude_1)
        latitude_2 = float(latitude_2)
        longitude_2 = float(longitude_2)

    except (ValueError, TypeError):

        return None

    radius = 6371.0

    latitude_1 = math.radians(latitude_1)
    latitude_2 = math.radians(latitude_2)

    delta_latitude = math.radians(
        latitude_2 - latitude_1
    )

    delta_longitude = math.radians(
        longitude_2 - longitude_1
    )

    a = (
        math.sin(delta_latitude / 2) ** 2
        +
        math.cos(latitude_1)
        * math.cos(latitude_2)
        * math.sin(delta_longitude / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return radius * c


# ============================================================
# LOCATION SIMILARITY
# ============================================================

def location_similarity(lost_item, found_item):

    distance = calculate_distance_km(
        lost_item[LATITUDE],
        lost_item[LONGITUDE],
        found_item[LATITUDE],
        found_item[LONGITUDE]
    )

    if distance is None:
        return 0.0

    if distance <= 0.1:
        return 1.0

    if distance <= 0.25:
        return 0.8

    if distance <= 0.5:
        return 0.6

    if distance <= 1:
        return 0.4

    if distance <= 2:
        return 0.2

    return 0.0


# ============================================================
# DATE/TIME PARSING
# ============================================================

def parse_datetime(value):

    if not value:
        return None

    value = value.strip()

    formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y %H:%M",
        "%d/%m/%Y %H:%M:%S",
        "%d/%m/%Y %H:%M"
    ]

    for date_format in formats:

        try:
            return datetime.strptime(
                value,
                date_format
            )

        except ValueError:
            continue

    return None


# ============================================================
# DATE/TIME SIMILARITY
# ============================================================

def datetime_similarity(lost_item, found_item):

    lost_date = parse_datetime(
        lost_item[DATE_TIME]
    )

    found_date = parse_datetime(
        found_item[DATE_TIME]
    )

    if lost_date is None or found_date is None:
        return 0.0

    difference_hours = abs(
        (found_date - lost_date).total_seconds()
    ) / 3600

    if difference_hours <= 6:
        return 1.0

    if difference_hours <= 24:
        return 0.9

    if difference_hours <= 48:
        return 0.75

    if difference_hours <= 72:
        return 0.5

    if difference_hours <= 168:
        return 0.25

    return 0.0


# ============================================================
# IDENTIFYING DETAILS SIMILARITY
# ============================================================

def identifying_details_similarity(
    lost_item,
    found_item
):

    return text_similarity(
        lost_item[IDENTIFYING_DETAILS],
        found_item[IDENTIFYING_DETAILS]
    )


# ============================================================
# IMAGE SIMILARITY
# ============================================================

def image_similarity(lost_item, found_item):

    lost_image = normalize_text(
        lost_item[IMAGE_PATH]
    )

    found_image = normalize_text(
        found_item[IMAGE_PATH]
    )

    if not lost_image or not found_image:
        return 0.0

    if lost_image == found_image:
        return 1.0

    return 0.0


# ============================================================
# CALCULATE MATCH SCORE
# ============================================================

def calculate_match_score(lost_item, found_item):

    scores = {}

    scores["name"] = item_name_similarity(
        lost_item,
        found_item
    )

    scores["category"] = category_similarity(
        lost_item,
        found_item
    )

    scores["description"] = description_similarity(
        lost_item,
        found_item
    )

    scores["color"] = color_similarity(
        lost_item,
        found_item
    )

    scores["brand"] = brand_similarity(
        lost_item,
        found_item
    )

    scores["model"] = model_similarity(
        lost_item,
        found_item
    )

    scores["serial_number"] = serial_number_similarity(
        lost_item,
        found_item
    )

    scores["location"] = location_similarity(
        lost_item,
        found_item
    )

    scores["date_time"] = datetime_similarity(
        lost_item,
        found_item
    )

    scores["image"] = image_similarity(
        lost_item,
        found_item
    )

    scores["identifying_details"] = (
        identifying_details_similarity(
            lost_item,
            found_item
        )
    )

    # Exact serial number is the strongest identity signal.
    if (
        scores["serial_number"] == 1.0
        and normalize_text(lost_item[SERIAL_NUMBER])
    ):
        return 100.0, scores

    total_score = 0.0

    for signal, weight in MATCH_WEIGHTS.items():

        total_score += scores[signal] * weight

    return round(total_score, 2), scores


# ============================================================
# MATCH LEVEL
# ============================================================

def get_match_level(score):

    if score >= 85:
        return "Strong Match"

    if score >= 70:
        return "High Possible Match"

    if score >= 55:
        return "Possible Match"

    if score >= 40:
        return "Weak Match"

    return "Low Match"


# ============================================================
# CHECK EXISTING MATCH RELATIONSHIP
# ============================================================

def existing_confirmed_relationship(
    lost_id,
    found_id
):

    try:

        fp = open(
            MATCH_HISTORY_FILE,
            "r",
            newline=""
        )

        csr = csv.reader(fp)

        for row in csr:

            if len(row) < 6:
                continue

            existing_lost_id = row[1]
            existing_found_id = row[2]
            match_status = row[4]

            if (
                existing_lost_id == lost_id
                and existing_found_id == found_id
                and match_status == "Confirmed"
            ):

                fp.close()
                return True

        fp.close()

    except FileNotFoundError:

        return False

    return False


# ============================================================
# FIND MATCHES
# ============================================================

def match_lost_found_items(
    found_item=None,
    lost_items=None
):

    if found_item is None:

        return []

    if lost_items is None:

        try:

            fp = open(
                LOST_FOUND_FILE,
                "r",
                newline=""
            )

            csr = csv.reader(fp)

            lost_items = []

            for row in csr:

                if len(row) < 16:
                    continue

                lost_items.append(row)

            fp.close()

        except FileNotFoundError:

            return []

    matches = []

    for lost_item in lost_items:

        if len(lost_item) < 16:
            continue

        # Only currently unresolved Lost reports
        if lost_item[STATUS] != "Lost":
            continue

        # Never compare an item with itself
        if lost_item[ITEM_ID] == found_item[ITEM_ID]:
            continue

        # Don't return an already confirmed relationship
        if existing_confirmed_relationship(
            lost_item[ITEM_ID],
            found_item[ITEM_ID]
        ):
            continue

        score, signal_scores = calculate_match_score(
            lost_item,
            found_item
        )

        if score < MINIMUM_MATCH_SCORE:
            continue

        matches.append({
            "lost_item": lost_item,
            "score": score,
            "match_level": get_match_level(score),
            "signals": signal_scores
        })

    # Highest-confidence matches first
    matches.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    return matches[:MAX_RESULTS]


# ============================================================
# DISPLAY MATCH DETAILS
# ============================================================

def display_match_details(match):

    lost_item = match["lost_item"]

    print("-" * 60)

    print("Lost Item ID :", lost_item[ITEM_ID])
    print("Item Name    :", lost_item[ITEM_NAME])
    print("Category     :", lost_item[CATEGORY])
    print("Match Score  :", f"{match['score']:.2f}%")
    print("Match Level  :", match["match_level"])

    print("-" * 60)

    print("Matching Signals:")

    for signal, score in match["signals"].items():

        print(
            f"{signal.replace('_', ' ').title():22}: "
            f"{score * 100:.1f}%"
        )

    print("-" * 60)