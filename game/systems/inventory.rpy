init python:
    evidence_notes = {
        "SUBJECT 67 ID": "Carved into the dead lookalike's wrist in Room 404.",
        "LOOP 67": "Cassette tape warning: don't trust the woman outside.",
        "LAB KEYCARD": "Found under the security desk. Opens the Reset Chamber.",
        "REPLACEMENT PROTOCOL": "Encrypted file linking Director Yuna to Subject 67.",
        "VAULT MASTER KEY": "Given by Subject 66. Opens the Harbor Core."
    }

screen evidence_viewer():

    modal True

    frame:
        align (0.5, 0.5)
        padding(40, 40)
        xmaximum 700

        vbox:
            spacing 15
            text "EVIDENCE FILES" size 40

            if not evidence:
                text "No evidence collected yet." size 20

            for item in evidence:
                textbutton item action SetVariable("selected_evidence", item)

            if selected_evidence != "":
                text evidence_notes.get(selected_evidence, "No notes.") size 20

            textbutton "close" action [SetVariable("selected_evidence", ""), Hide("evidence_viewer"), Return()]

screen global_hud():
    zorder 100
    frame:
        align (0.98, 0.98)
        padding (15, 15)
        vbox:
            spacing 5
            if sanity <= 50:
                text "Sanity: [sanity]/100 (UNSTABLE)" size 18 color "#ff4444"
                text "Subject: ???" size 16 color "#ff4444"
            else:
                text "Sanity: [sanity]/100" size 18
                text "Subject: 67" size 16

            bar value sanity range 100 xmaximum 180
            text "Suspicion: [suspicion]" size 18
            textbutton "Evidence" action show("evidence_viewer")
            textbutton "Close" action Hide("case_board")


label init_hud:
    show screen global_hud
    show screen sanity_overlay
    return
