# same python code used in Skills Test
# from your example ma'am
from pyscript import document

# code as the key, tuple of 4 details as the value
lost_items = {
    "LF-001": ("Silver key", "Library", "Personal item", "Good"),
    "LF-002": ("Black notebook", "Room 204", "School supply", "Used"),
    "LF-003": ("Film camera", "Art room", "Electronics", "Unclaimed"),
    "LF-004": ("Sealed envelope", "Rooftop", "Document", "Unopened"),
    "LF-005": ("Analog watch", "Gymnasium", "Accessory", "Scratched"),
    "LF-006": ("White headphones", "Cafeteria", "Electronics", "Good"),
}


def element_checker(e):
    # clears the previous result before another search
    document.getElementById("result").innerHTML = ""

    # uses upper so like even if someone enters lf-001, it becomes
    # LF-001 so it matches the code stored in the dictionary.
    element1 = document.getElementById("element_name").value.strip().upper()

    # .get() from your example ma'am. default tuple if no matching key
    # still 4 values, so the indexes below work either way
    result = lost_items.get(
        element1,
        ("Record not found", "-", "-", "-"),
    )
    # result[0] to result[3] in the same order as the tuple
    # separate rows so the label stays beside its value
    document.getElementById("result").innerHTML = f"""
        <div class="status">STATUS / SEARCH COMPLETE</div>
        <div class="record-row"><span>Object code</span><strong>{element1}</strong></div>
        <div class="record-row"><span>Item name</span><strong>{result[0]}</strong></div>
        <div class="record-row"><span>Last location</span><strong>{result[1]}</strong></div>
        <div class="record-row"><span>Category</span><strong>{result[2]}</strong></div>
        <div class="record-row"><span>Condition</span><strong>{result[3]}</strong></div>
    """
