# School Club Information
from pyscript import document

clubs = {
    "Basketball Club": {
        "Description": "A club for Basketball players of all skill levels.",
        "Meeting Time": "Monday 3:00 - 5:00 PM",
        "Location": "Quadrangle",
        "Moderator": "Mr. Shrestha",
        "Members": 40
    },
    "Science Club": {
        "Description": "A club for students who experiments.",
        "Meeting Time": "Friday 4:00 - 5:00 PM",
        "Location": "Room 607",
        "Moderator": "Mr. Ngo",
        "Members": 15
    },
    "Dance Club": {
        "Description": "A creative space for dancing.",
        "Meeting Time": "Tuesday 3:00 - 5:30 PM",
        "Location": "Room 807",
        "Moderator": "Mr. Rivera",
        "Members": 25
    }
}



def show_info(e):
    selected = document.getElementById("clubSelect").value
    club = clubs[selected]

    text = f"""
    <h3 class='club-title'>{selected}</h3>
    <p><strong>Description:</strong> {club["Description"]}</p>
    <p><strong>Meeting Time:</strong> {club["Meeting Time"]}</p>
    <p><strong>Location:</strong> {club["Location"]}</p>
    <p><strong>Moderator:</strong> {club["Moderator"]}</p>
    <p><strong>Number of Members:</strong> {club["Members"]}</p>
    """

    document.getElementById("output").innerHTML = text
