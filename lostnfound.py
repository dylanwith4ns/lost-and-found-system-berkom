import string

# database wit all reported items
items_db = [
    {"status": "found", "desc": "Black leather wallet with silver zipper"},
    {"status": "found", "desc": "Blue Owala water bottle"},
    {"status": "missing", "desc": "Red Nike backpack with math book"}
]

STOP_WORDS = {"a", "an", "the", "with", "in", "on", "my", "i", "lost", "found", "is"}

def clean(text):
    text = text.lower().translate(str.maketrans("", "", string.punctuation))
    return set(text.split()) - STOP_WORDS

def find_matches(description, target_status):
    query_words = clean(description)
    results = []

    for item in items_db:
        if item["status"] == target_status:
            item_words = clean(item["desc"])
            overlap = query_words & item_words
            total = query_words | item_words
            score = round((len(overlap) / len(total)) * 100, 1) if total else 0

            if score > 0:
                results.append((score, item["desc"]))

    results.sort(reverse=True)
    return results

# main menu
while True:
    print("\n1. Report a FOUND item")
    print("2. Report a MISSING item (and search matches)")
    print("3. Exit")
    choice = input("Choose (1/2/3): ")

    if choice == "1":
        desc = input("Describe the item you found: ")
        items_db.append({"status": "found", "desc": desc})
        print("Saved! Checking if anyone reported it missing...")
        
        for score, match in find_matches(desc, "missing"):
            print(f" -> [{score}% Match] Missing report: {match}")

    elif choice == "2":
        desc = input("Describe your missing item: ")
        items_db.append({"status": "missing", "desc": desc})
        print("Report filed! Searching found items...")

        matches = find_matches(desc, "found")
        if not matches:
            print(" -> No matches yet, your report is saved.")
        else:
            for score, match in matches:
                print(f" -> [{score}% Match] Found item: {match}")

    elif choice == "3":
        break