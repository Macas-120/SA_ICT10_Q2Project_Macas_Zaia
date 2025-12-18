from pyscript import display, document

def general_weighted_average(e):
    # Clear previous output
    document.getElementById('student_info').innerHTML = ""
    document.getElementById('summary').innerHTML = ""
    document.getElementById('output').innerHTML = ""

    # Get name
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    # Get grades
    chemistry = float(document.getElementById('chemistry').value)
    math = float(document.getElementById('math').value)
    english = float(document.getElementById('english').value)
    german = float(document.getElementById('german').value)
    music = float(document.getElementById('music').value)
    pe = float(document.getElementById('pe').value)

    # Weights (you can adjust these)
    weights = {
        "Chemistry": 5,
        "Math": 5,
        "English": 5,
        "German": 3,
        "Music": 2,
        "PE": 1
    }

    weighted_sum = (
        chemistry * weights["Chemistry"] +
        math * weights["Math"] +
        english * weights["English"] +
        german * weights["German"] +
        music * weights["Music"] +
        pe * weights["PE"]
    )

    total_units = sum(weights.values())
    gwa = weighted_sum / total_units

    summary = f"""
Chemistry: {chemistry:.0f}
Math: {math:.0f}
English: {english:.0f}
German: {german:.0f}
Music: {music:.0f}
PE: {pe:.0f}
"""

    display(f"Name: {first_name} {last_name}", target="student_info")
    display(summary, target="summary")
    display(f"Your General Weighted Average is {gwa:.2f}", target="output")
