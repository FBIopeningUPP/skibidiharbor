init python:
    achivement_list = {
        "67th Reset": "Survived Chapter 4's reset chamber",
        "Admin Perms": "Solved the Memory 003 puzzle in Chapter 5",
        "True Detective": "Collected 4 or more pieces of evidence",
        "Brainrot Survivor": "Finished Chapter 10 with 50+ Sanity.",
        "Loop Breaker": "Unlocked the Break the Loop ending"
    }

screen achivements_screen():
    tag menu
    use game_menu(_("Achievements"), scroll="viewport"):
        vbox:
            spacing 15
            text "Unlocked: [len(persistent.achievement)] / 5" size 28
            for name in achievement_list:
                if name in persistent.achievement:
                    text "[name] - [achievement_list[name]]" size 22
                else:
                    text "[name] - LOCKED" size 22
