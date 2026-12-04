screen evidence_viewer():

    modal True

    frame:
        align (0.5, 0.5)
        padding (40, 40)

        vbox:
            spacing 15

            text "EVIDENCE FILES" size 40

            for item in evidence:
                    text item

            textbutton "close" action [Hide("evidence_viewer"), Return()]

screen global_hud():
    zorder 100
    frame:
        align (0.98, 0.02)
        padding (15, 15)
        vbox:
            text "Sanity: [sanity]" size 20
            textbutton "Evidence" action Show("evidence_viewer")
