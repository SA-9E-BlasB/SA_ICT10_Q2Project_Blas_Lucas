# same python code used in Drill 2
from pyscript import document

# starting sets per grade. only unique names in each set
grade_7 = {"Yuji Itadori", "Megumi Fushiguro", "Nobara Kugisaki", "Maki Zenin"}
grade_8 = {"Yuta Okkotsu", "Toge Inumaki", "Aoi Todo", "Kasumi Miwa"}
grade_9 = {"Satoru Gojo", "Suguru Geto", "Kento Nanami", "Shoko Ieiri"}
grade_10 = {"Toji Fushiguro", "Ryomen Sukuna"}
# separate set for the newly added names
new_members = set()


def show_members():
    # | for union. all 5 sets into one, duplicates removed
    all_members = grade_7 | grade_8 | grade_9 | grade_10 | new_members
    # sorted for alphabetical order, since sets have no fixed order
    # map applies the lambda to each name, then join combines the list items
    member_rows = "".join(
        map(lambda name: f"<li>{name}</li>", sorted(all_members))
    )
    # len of the union, not the sum of each set (possible duplicates)
    # :02d for at least 2 digits, then the list below it
    document.getElementById("output").innerHTML = f"""
        <div class="total-box">
            <div>
                <span>REGISTERED MEMBERS</span>
                <p>Unique names across all grade levels</p>
            </div>
            <strong>{len(all_members):02d}</strong>
        </div>
        <div class="list-heading">MEMBER ROSTER <span>A–Z</span></div>
        <ul class="member-list">{member_rows}</ul>
    """


def result_checker(event):
    # gets what was typed in both boxes. strip removes spaces at the ends
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()

    # the f-string combines both names with a space between them
    full_name = f"{first_name} {last_name}".strip()
    # set difference. if one input is empty, full_name ends up
    # the same as one of the names being subtracted, so nothing gets added
    # update merges whats left into new_members
    valid_members = {full_name} - {"", first_name, last_name}
    new_members.update(valid_members)
    # clear both inputs, then call show_members again for the new count/list
    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""
    show_members()


# runs once when the page loads so the starting roster appears right away
show_members()
