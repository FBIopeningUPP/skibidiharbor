label chapter_09:

    scene black

    call init_hud

    $ persistent.unlocked_chapter = max(persistent.unlocked_chapter, 9)

    "CHAPTER 9: HARBOR BLACKCOUT"

    "every streetlight in skibidi harbor flickers out at once"

    "ATTEMPT 68: CITYWIDE RESET IN 60 seconds"

    jay "bro why is the whole city in windows update"

    jump ch9_core_gate

label ch9_core_gate:

    "you reach the harbor core doors"

    if "VAULT MASTER KEY" in evidence:
        "subject 66's master key clicks open the blast door"

        jay "w KEY"

    else:

        "the keypad sparks-you force the emergency hatch open instead"
        $ sanity = max(0, sanity - 5)

    "iside, yuna is waiting by the reset core while aggents surrender the catwalk"

    if agent_reputation > 0:
        unknown "subject 67, you cooperated before. dont throw it away now"
    jump ch9_fraction_lock

screen ch9_timer():
    timer 8.0 action [Hide("ch9_timer"), Jump("ch9_timeout")]
    text "DECIDE FAST - 8s!" at glitch:
        align (0.5, 0.15)
        size 32
        color "#ff3333"

label ch9_fraction_lock:

    yuna "jay, step away from the agents. we can shut it down together"

    unknown "subject 67, stand down and accept attempt 68"

    if suspicion >= 2:
        jay "ive seen the burnt clipboard and the arcade drives. youre both lying"

    if yuna_trust > 0:
        yuna "jay, i only lied to keep you alive through 67 resets"
    else:
        yuna "say whatever you want, 67. youre stiill my backup"

    show screen ch9_timer
    menu:
        "side with yuna":
            hide screen ch9_timer
            $ yuna_trust += 2
            jay "alright yuna, lets finish this"
            jump ch9_end

        "side with the agents":
            hide screen ch9_timer
            $ agent_reputation += 2
            jay "sorry yuna, im tired of running"
            jump ch9_end

        "go rogue and overload the core":
            hide screen ch9_timer
            $ sanity = max(0, sanity - 10)
            jay "nah nobody gets the core"
            jump ch9_end

label ch9_timeout:
    $ sanity = max(0, sanity - 15)
    jay "bro i froze up"
    jump ch9_end

label ch9_end:

    "the countdown hits 10 seconds"

    "END OF CHAPTER 9"

    return
