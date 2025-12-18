from pyscript import display, document

clubs = {
    "Basketball": "Basketball Club\nPractice: Monday & Wednesday\nCoach: Coach Carr\nLocation: Gym",
    "Band Geeks": "Band Geeks\nMeets daily after school\nDirector: Ms. Hart\nLocation: Music Room",
    "Mathletes": "Mathletes\nCoach: Ms. Norbury\nLocation: Calculus Classroom",
    "Volleyball": "Volleyball Team\nPractice Tue/Thu\nCoach: Ms. Lopez\nLocation: Gym",
    "Cheerleaders": "Cheer Squad\nPractice Mon/Wed/Fri\nCoach: Ms. Green\nLocation: Gym",
    "Wrestling": "Wrestling Team\nPractices every weekday\nCoach: Coach Carr\nLocation: Gym",
}

def show_club_info(e):
    selected = document.getElementById("club-select").value
    info = clubs.get(selected)

    if not info:
        display("Select a club to see information.", target="club-info")
        return

    display(info, target="club-info")
