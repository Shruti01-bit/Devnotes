from django.shortcuts import render
import json


# Create your views here.
def home(request):
    with open("notes_data.json", "r") as f:
        notes = json.load(f)

    if request.method == "POST":
        delete_index = request.POST.get("delete_index")
        if delete_index is not None:
            try:
                index = int(delete_index)
                if 0 <= index < len(notes):
                    notes.pop(index)
            except ValueError:
                pass
        else:
            note = request.POST.get("note", "").strip()
            if note:
                notes.append(note)

        with open("notes_data.json", "w") as f:
            json.dump(notes, f, indent=4)

    return render(request, "notes/home.html", {
        "notes": notes
    })


