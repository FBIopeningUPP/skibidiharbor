screen case_board():
    modal True
    frame:
        align (0.5, 0.5)
        padding (40, 40)
        xmaximum 750
        background Frame(Solid("#0b0f17e6"), 4, 4)
        vbox:
            spacing 15
            text "CASE BOARD - SKIBIDI HARBOR" size 34 color "#66ff99"

            if body_examined:
                text "1. Who am I? -> Subject 67 (Replacement Instance)" size 20
            else:
                text "1. Who am I? -> ???" size 20

            if chamber_logs_read:
                text "2. Who runs Operation Rizz? -> Director Yuna" size 20
            else:
                text "2. Who runs Operation Rizz? -> ???" size 20

            if memory_correct:
                text "3. Memory 003 -> Altered by Director Yuna" size 20
            else:
                text "3. Memory 003 -> ???" size 20

            if "SUBJECT 66" in persistent.codex:
                text "4. Who is Subject 66? -> Surviving clone from Attempt 01" size 20
            else:
                text "4. Who is Subject 66? -> ???" size 20

            textbutton _("Close") action Hide("case_board")
