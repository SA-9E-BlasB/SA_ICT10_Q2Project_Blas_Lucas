# same python code used in SW1
from pyscript import document


def result_checker(e):
    # these are the names of the club members, just using made-up names
    club_members = [
        'Satoru Gojo', 'Yuji Itadori', 'Megumi Fushiguro',
        'Nobara Kugisaki', 'Yuta Okkotsu', 'Ryomen Sukuna'
    ]

    # gets what was typed into the first name box
    f_name = document.getElementById('first_name').value.strip()

    # same thing but for the last name box
    l_name = document.getElementById('last_name').value.strip()
    # joins both names together with a space in between
    candidate = f_name + ' ' + l_name

    # checks the name against the list. lower() on both sides
    # so the capitalization of the input doesnt matter
    member_checker = candidate.lower() in [
        member.lower() for member in club_members
    ]
    # false = 0, true = 1. used as the index of the tuple below
    messages = (
        f'Sorry {candidate}, your name is not on the list.',
        f'Congratulations {candidate}! You are now part of the ICT club.'
    )

    # shows the correct message in the result box on the webpage
    document.getElementById('output').innerText = messages[member_checker]
