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

        "IDENTITY VERIFIED: SUBJECT 67"

        "SECONDARY AUTHENTICATION REQUIRED"

        jump hacking_terminal

    else:

        "ACCESS DENIED - KEYCARD REQUIRED"
        
        jay "bro wheretf is the admin"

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

label hacking_terminal:

    "SECURTY TERMINAL v6.7"

    "ENTER THREE DIGIT ACCESS CODE"

    "HINT: YOUR SUBJECT NUMBER"

    menu:

        "enter 404":
            jump hack_failed

        "enter 067":
            jump hack_success

        "enter 777":
            jump hack_failed
        
        "enter 999":
            jump hack_failed

label hack_failed:

    $ hack_attempts += 1
    $ security_alert += 1

    "INCORRECT ACCESS CODE"

    if hack_attempts >= 3:

        "MAXIMUM LOCKDOWN ACTIVATED"

        "SECURITY LOCKDOWN ACTIVAAATED"

        jay "BRO got banned from his own brain"

        jump hack_lockdown
    
    else:

        jay "nah let me cook"

        jump hacking_terminal

label hack_success:

    $ door_unlocked = True

    "ACCESS GRANTED"

    "WELCOME BACK, ADMINSTRATOR 67"

    jay "WAIT IM THE ADMIN???"

    jump reset_chamber

label hack_lockdown:

    "a security drone activatesd"

    "red lights begin flashing"

    unknown "UNAUTHORIZED ACCESS DETECTED"

    jay "bro spwnaed the final boss"

    "you crawl through an mergency maintence hatch"

    $ sanity = max(0, sanity - 10)

    jump reset_chamber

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