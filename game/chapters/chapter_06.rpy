label chapter_06:

    scene black

    call init_hud

    $ persistent.unlocked_chapter = max(persistent.unlocked_chapter, 6)

    "CHAPTER 6: IDENTITY CRISIS"

    "alarms are screamign everywhere"

    if agent_choice == "escape":
        "the subway tunnel starts shaking"
        jay "bro this place is held together by duct tape"
    else:
        "heavy boots echo outside the facility"
        jay "nah they really sent the whole squad"

    jump ch6_yuna_check

label ch6_yuna_check:

    if yuna_found:
        yuna "jay we have to move right now"
        if memory_correct:
            jay "nah hold on director yuna, we need to talk"
        else:
            jay "bro why are u always spawning out of nowhere"
    else:
        call screen phone_text("YUNA", "jay, get to the roof. dont trust anyone down there")
    jump ch6_construction

label ch6_construction:

    jay "why did u edit memory 003"

    yuna "because if u saw the original, you wouldnt survive the truth"

    if suspicion > 0:
        "you notice yunas hands are shaking-she's hiding somethin bigger"

    if "LOOP 67" in evidence:
        jay "even the cassette from room 404 told me not to trust you"
        yuna "that cassette was recorded by attempt 66, jay. he want you to fail"

    if sanity <= 50:
        "for a split second, yunas face flickers into static" with red_flash
        jay "bro did your textures just fail to load"

    menu:
        "trust her for now":
            $ yuna_trust += memory_01_seen
            yuna "stay close. ill explain everything on the roof"
            jump ch6_raid

        "call her out":
            $ yuna_trust -= memory_01_seen
            jay "nah you got the admin perms to my brain im not trusting tht"
            yuna "fine then run on your own"
            jump ch6_raid

label ch6_raid:

    "the door blows open"

    unknown "SUBJECT 67, hands up"

    jay "bro i just woke up twice today leave me alone"

    if yuna_trust > 0:
        "yuna pulls you toward the emergency stairwell"
    else:
        "you spring up the stairs alone as bulletts spark behind you"

    "END OF CHAPTER 6"

    jump chapter_07
