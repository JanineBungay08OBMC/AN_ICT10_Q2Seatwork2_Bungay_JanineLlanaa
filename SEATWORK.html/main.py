from js import document

def calculate():
    first = document.getElementById("first").value
    last = document.getElementById("last").value

    fields = ["science", "math", "english", "filipino", "ict", "pe"]
    grades = []

    for f in fields:
        val = document.getElementById(f).value
        if val == "":
            document.getElementById("result").innerHTML = "⚠️ Please complete all fields!"
            return
        grades.append(float(val))

    gwa = sum(grades) / len(grades)
    document.getElementById("result").innerHTML = f"🎓 {first} {last}'s GWA is: <b>{gwa:.2f}</b>"

def clear_fields():
    for field in ["first", "last", "science", "math", "english", "filipino", "ict", "pe"]:
        document.getElementById(field).value = ""
    document.getElementById("result").innerHTML = ""
