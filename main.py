from pyscript import document

def information(event):
    club = document.getElementById("club").value
    info_box = document.getElementById("info")
    output = document.getElementById("clubinfo")

    info_box.style.display = "block"
    if club == "choose" or club == "":
        output.innerText = "ATENEO"
    
    elif club == "club1":
        output.innerText = (
            "Debate Club\n"
            "A club where students practice public speaking, argumentation, and critical thinking by debating current events, ethical issues, and fun topics in a structured setting."

        )

    elif club == "club2":
        output.innerText = (
            "Science Club\n"
            "A hands-on club for students who enjoy experiments, science projects, and exploring how things work, often participating in competitions or school science fairs."

        )

    elif club == "club3":
        output.innerText = (
            "Art Club\n" 
            "A creative space where students can draw, paint, sculpt, and explore different art styles and techniques while expressing themselves freely."
        )
    elif club == "club4":
        output.innerText = (
            "Environmental Club\n" 
            "A club focused on protecting the environment through activities like recycling programs, campus cleanups, and raising awareness about sustainability."
        )
    elif club == "club5":
        output.innerText = (
            "Student Leadership Club\n" 
            "A group dedicated to developing leadership skills, teamwork, and responsibility by organizing school events, volunteering, and representing student voices."
        )