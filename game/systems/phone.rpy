screen phone_text(sender, msg):
    modal true
    frame:
        background Frame(Solid("#07140ee6"), 4, 4)
        align (0.5, 0.5)
        padding (30, 30)
        xmaximum 500
        vbox:
            spacing 12
            text "MESSAGE FROM: [sender]" size 20 color "#66ff99"
            text "[msg]" size 24
            textbutton _("Close") action Return()
