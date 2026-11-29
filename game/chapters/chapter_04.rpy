label chapter_04:

    scene black

    "SKIBIDI HARBOR: THE 67th RESET"

    "a countdown appears"

    "MEMORY RESET IN 10 MINUTES"

    jay "bro even my brain has a subscription expiry"

    if agent_choice == "escape":

        yuna "jay we need to stop the reset"

        jay "how tf"

        yuna "theres a control terminal beneath sigma hotel"
    
    else:

        unknown "subject 67 proceed to the reset chamber"

        jay "bro im not updating windows agin"

    jump lab_entrance

label lab_entrance:

    "you enter an underground laboratary"

    "a locked security door blocks the corridor"

    menu:
        "inspect the securty desk":
            jump inspect_security_desk

        "approach the lcoked door":
            jump security_door

label inspect_security_desk:

    "you find an abandoned security desk"

    "a keycard is lying underneath a keyboard"

    if not lab_keycard:

        $ lab_keycard = True
        $ evidence.append("LAB KEYCARD")

    jay "free loot lets go"

    jump lab_entrance

label security_door:

    if lab_keycard:

        "you swipe the keycard"

        "ACCESS GRANTED"

        jump reset_chamber
    
    else:

        "ACCESS DENIED"

        jay "bro where is the admin"

        jump lab_entrance
    
label reset_chamber:

    "hundreds of glass chambers line the walls"

    "one contains a body identical to jay"

    jay "nah bro got mass produced"

    if memory_recovered:

        "you recognize the man from your recovered memory"

        jay "i was here before"

    else:

        "the face looks familiar"

        "but you cannot remember why"

    jump reset_decision


label reset_decision:

    menu:
        "stop the reset":
            $ reset_stopped = True
            jump chapter_04_end

        "allow the reset":
            $ reset_stopped = False
            jump chapter_04_end


label chapter_04_end:

    scene black

    if reset_stopped:

        "RESET PROTOCOL TERMINATED"

        unknown "you just made a terrible mistake"

    else:

        "MEMORY RESET INITIATED"

        unknown "welcome to attempt 68"

    "END OF CHAPTER 4"

    return