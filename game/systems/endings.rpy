screen endings_screen():
    tag menu


    use game_menu(_("Endings"), scroll="viewport"):

        vbox:
            spacing 15

            text "Unlocked Endings: [len(persistent.endings)] / 4" size 30

            for name in ["Break the Loop", "Forever 67", "System Reboot" , "Brainrot Singuliarity"]:
                if name in persistent.endings:
                    text "[name] - UNLOCKED" size 24
                else:
                    text "??? - LOCKED" size 24
