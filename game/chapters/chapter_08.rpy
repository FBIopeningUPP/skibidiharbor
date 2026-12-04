label chapter_08:

    scene black

    call init_hud

    $ persistent.unlocked_chapter = max(persistent.unlocked_chapter, 8)

    "CHAPTER 8: SUBJECT 66"

    "a hidden elevator beneath the arcade drops into a freezing concrete vault"

    "rows of 3d pritners hum in the dark"

    jay "nah bro this is litreally a jay factory"

    menu:
        "check printer #67":
            "the tray is still warm, your name is on the print queue"
            $ sanity = max(0, sanity - 5)

        "check the burnt clipboard":
            "ATTEMPT 01 - SUBEJCT 66 TERMINATION FAILED"
            $ suspicion += 1

    jump ch8_subject_66

label ch8_subject_66:

    "a scarred figure steps out from behind the printers"

    unknown "took you long enough 67"

    jay "wait youre the guy from the hotel. the one who said i burned you"

    unknown " i am subject 66. yuna left me in the fire and printed you to replace men"

    if "SUBJECT 66" not in persistent.codex:
        $ persistent.codex.append("SUBJECT 66")

    if sanity <= 50:
        "for a second, eveyr 3d printer whispes your name at once" with vpunch
        jay "nah my brain needs a reboot"
    menu:
        "ask who runs the agents":
            unknown "the city council. they fund operation rizz to erase witness"
            jump ch8_choice
        "ask why he didnt die":
            $ sanity = max(0, sanity - 5)
            unknown "because the 3d printer doesnt print souls,, jay just leftovers"
            jump ch8_choice

label ch8_choice:

    unknown " help me burn the core tonight or walk away and wait for attempt 68"

    menu:
        "take his master key":
            $ evidence.append("VAULT MASTER KEY")
            $ yuna_trust -= 1
            jay "alright. lets see what this key opens"
            jump ch8_end

        "refuse and leave":
            $ yuna_trust += 1
            jay "nah im not starting another fire"
            jump ch8_end

label ch8_end:

    "sirens echo from the harbor above"

    call screen phone_text("UNKNOWN", "subject 67, dont trust either of them")

    "END OF CHAPTER 8"

    jump chapter_09
