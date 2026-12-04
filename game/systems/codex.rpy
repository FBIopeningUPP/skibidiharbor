init python:
    codex_entries = {
        "SUBJECT 67": "Replacement instance printed inside sigma hotel.",
        "OPERATION RIZZ": "Classified memory reconstrucion experiemtn.",
        "DIRECTOR YUNA": "Project lead with level 67 access to jays brain",
        "SUBJECT 66": "Surviving earlier clone from the Attempy 01 lab fire."
    }

screen codex_screen():
    tag menu
    use game_menu(_("Codex"), scroll="viewport"):
        vbox:
            spacing 15
            for title in ["SUBJECT 67", "OPERATION RIZZ", "DIRECTOR YUNA", "SUBJECT 66"]:
                if title in persistent.codex:
                    text "[title]: [codex_entries[title]]" size 22
                else:
                    text "[title]: ??? (LOCKED)" size 22
