label chapter_03:

    scene black

    call init_hud

    $ persistent.unlocked_chapter = max(persistent.unlocked_chapter, 3)

    "CHAPTER 3: OPERATION RIZZ"

    "Skibidi Harbor - 4:04 AM"

    if agent_choice == "escape":

        "you wake up inside an abandoned subway station"

        "yuna is sitting beside you"

        jay "bro where tf are we"

        yuna "somewhere they cant track us"

        jay "this place smells like expired discord nitro"

        jump subway_intro

    elif agent_choice == "surrender":

        "you wake up strapped to a metal chair"

        "a camera watches your every movement"

        unknown "subject 67 welcome home"

        jay "this airbb is NOT getting five stars"

        jump interrogation_intro

    else:

        "you wake up in a unfamiliar room"

        jay "where tf am i"

        jump interrogation_intro

label subway_intro:

    "yuna places a stolen folder on the table"

    "PROJECT: OPERATION RIZZ"

    jay "who tf names a goverment project operation rizz"

    yuna "someone who wanted nobody to take it seriously"

    if yuna_trust > 0:

        yuna "jay theres something i havnet told you"

        jay "girl u have like 67 secrets"

        yuna "i helped create this project"

        jay "WHAT"

    else:

        jay "how do i know this folder isnt fake"

        yuna "you dont"

        jay "very reassuring"

    "inside the folder is a photograph of jay"

    "IDENTIFY: CLASSIFIED"

    jump operation_rizz_reveal

label interrogation_intro:

    "a monitor switches  on"

    unknown "do you remember your real name"

    jay "jay"

    unknown "incorrect"

    "the monitor displays a classified document"

    "PROJECT: OPERATION RIZZ"

    "SUBJECT 67: MEMERO RECONSTRUCITON"

    "ATTEMPT NUMBER: 67"

    jay "bro im litrelly a corrupted save file"

    jump operation_rizz_reveal

label operation_rizz_reveal:

    "SUBJECT 67"

    "MEMORY RECONSTRUCTION EXPERIMENT"

    "ATTEMPT NUMBER: 67"

    "STATUS: UNSTABLE"

    "ORIGINAL SUBJECT: DECEASED"

    "CURRENT SUBJECT: REPLACEMENT"

    if "OPERATION RIZZ" not in persistent.codex:
        $ persistent.codex.append("OPERATOIN RIZZ")

    jay "so my whole life is basically a corrupted save file"

    "a new file appears"

    "JAY_ORIGINAL_001"

    "MEMORY ARCHIVE DETECTED"

    "WARNING: MEMORY MAY CAUSE PSYCHOLOGICAL DAMAGE"

    jay "bro my brain got malware"

    jump memory_terminal

label memory_terminal:

    menu:

        "recover the deleted memory":
            jump recover_memory

        "permanently destroy the memory":
            jump destroy_memory

label recover_memory:

    $ memory_recovered = True
    $ memory_destroyed = False
    $ sanity = max(0, sanity - 20)

    scene black

    call init_hud

    "the screen flashes white"

    "you remember standing inside a laboratory"

    "a man who looks exactly like you is strapped to a chair"

    unknown " the original subject is ready for termination"

    "yoou remember holding a gun"

    jay "wait... was that me?????"

    jump memory_scene_end

label destroy_memory:

    $ memory_destroyed = True
    $ memory_recovered = False
    $ sanity = min(100, sanity + 5)

    "MEMORY DELETION CONFIRMED"

    jay "some things are better left in the recyle bin"

    "but for a moment, you hear someone screaming"

    jump memory_scene_end

label memory_scene_end:

    if memory_recovered:

        "a new memory flashes thorugh your mind"

        "the man in the chair whispers your name"

        unknown "you were never supposed to replace me"

    else:

        "the terminal displays one final message"

        "YOU HAVE DELETED THIS MEMROY 66 TIMES BEFORE"

        jay "bro even my brain has a recycle bin"

    if sanity <= 70:

        "the walls begin breathing"

        "you hear footsteps behind you"

        "but nobody is there"

        jay "year i definitely need ot update my drivers"

    "a final message appears"

    "SUBJECT 67 - NEXT RESET SCHEDULED"

    "TIME REAMINING: UNKNOWN"

    "END OF CHPATER 3"

    jump chapter_04
