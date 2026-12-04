label chapter_04:

    scene black

    call init_hud

    $ persistent.unlocked_chapter = max(persistent.unlocked_chapter, 4)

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

    jump chamber_investigation

label chamber_investigation:

    menu:

        "examine the body":
            jump examine_chamber_body

        "read the experiment logs":
            jump read_experiment_logs

        "access the security camera":
            jump inspect_chamber_camera

        "access the hidden archive" if chamber_logs_read and chamber_camera_checked and not secret_file_found:
            jump hidden_archive

        "activate the reset terminal" if chamber_body_examined:
            jump reset_decision

label reset_decision:

    menu:
        "let the printer decide" if sanity <= 50:
            $ sanity = max(0, sanity - 10)
            $ reset_stopped = False
            jay "bro i just let RNesus take the wheel"
            jump chapter_04_end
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

    call screen phone_text("UNKNOWN", "wrong code, 67. crawl through the hatch")

    unknown "UNAUTHORIZED ACCESS DETECTED"

    jay "bro spwnaed the final boss"

    "you crawl through an mergency maintence hatch"

    $ sanity = max(0, sanity - 10)

    jump reset_chamber

label examine_chamber_body:

    "you approach the glass chamber"

    "the body looks exactly like you"

    "a label is attached to the glass"

    "ORGINAL SUBJECT: JAY"

    "STATUS: TERMINATED"

    if memory_recovered:

        "you recognize the man from your receovred memory"

        jay "i remember holding that gun"

    else:

        jay "why does this guy look like my character preset"

    $ chamber_body_examined = True

    jump chamber_investigation

label read_experiment_logs:

    "you open the experiemnt logs"

    "ATTEMPT 01: FAILED"
    "ATTEMPT 02: FAILED"
    "ATTEMPT 03: FAILED"
    "ATTEMPT 04: FAILED"

    "a finaly entry catches your attention"

    "PROJECT DIRECTOR: YUNA"

    if "DIRECTOR YUNA" not in persistent.codex:
        $ persistent.codex.append("DIERCTOR YUNA")

    jay "NAH SHE WAS THE ADMIN THIS WHOEL TIME"

    $ chamber_logs_read = True

    jump chamber_investigation

label inspect_chamber_camera:

    "you access the security recordings"

    "FOOTAGE: 03:33 AM"

    "the recording shows yuna entering the lab"

    "she approaches the original jay"

    "the footage suddenly cuts to black"

    jay "bro the cctv got plot armor"

    $ chamber_camera_checked = True

    jump chamber_investigation

label hidden_archive:

    "you copy an encrypted file from the hidden archive"

    $ secret_file_found = True
    $ evidence.append("REPLACEMENT PROTOCOL")

    jump chamber_investigation

label chapter_04_end:

    scene black

    call init_hud

    if reset_stopped:

        "RESET PROTOCOL TERMINATED"

        unknown "you just made a terrible mistake"

    else:

        "MEMORY RESET INITIATED"

        unknown "welcome to attempt 68"

    if secret_file_found:

        "a hidden message appears"

        "DIRECTOR YUNA: identity compormosied"

        "SUBJECT 67: replacement protcol activateed"

        jay "bro i think im the villian"

    "END OF CHAPTER 4"

    if "67th Reset" not in persistent.achievements:
        $ persistent.achievement.append("67th Reset")

    jump chapter_05
