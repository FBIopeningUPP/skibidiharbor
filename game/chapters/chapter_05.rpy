label chapter_05:

    scene black

    call init_hud

    $ renpy.change_window_title("Skibidi Harbor - SUBJECT 67")

    $ persistent.unlocked_chapter = max(persistent.unlocked_chapter, 5)

    "CHAPTER 5: FALSE MEMORIES"

    if reset_stopped:
        jump chapter_05_lab
    else:
        jump chapter_05_hotel

label chapter_05_lab:

    "the lab is completely dark"

    "a red emergency light begins flashing"

    jay "bro forget to pay the electricity bill"

    "a computer suddenly switches on"

    "SUBJECT 67: BACKUP INSTANCE"

    jay "backup? what happend to the original ones"

    jump chapter_05_archive

label chapter_05_hotel:

    scene black

    "you wake up inside a cripsy hotel room sxy hotel room"

    "tv buzzes"

    "u hear kendrick lamar diss from the tv"

    "you turn towards the bed"

    "someone is lying under the blanket"

    jay "bro who invited another person"

    "you pull the blanket away"

    "its yuna"

    $ yuna_found = True

    jay "WHAT THE FUCCCCCCK"

    jump chapter_05_archive

label chapter_05_archive:

    "THE MEMORY ARCHIVE"

    "three corrupted memory files appear on a screen"

    jump archive_menu

label archive_menu:

    menu:
        "open memory 001":
            jump archive_memory_01
        "open memory 002":
            jump archive_memory_02
        "open memory 003":
            jump archive_memory_03
        "open memory 004" if memory_01_seen and memory_02_seen and memory_03_seen:
            jump archive_memory_04
        "reconstruct the memories" if memory_01_seen and memory_02_seen and memory_03_seen and memory_04_seen and not memory_answered:
            jump memory_puzzle
        "leave the archive" if memory_answered:
            jump chapter_05_end

label archive_memory_01:

    "MEMORY 001- SIGMA HOTEL"

    "you see urself standing outside room 404"

    "the wall clock reads 67:67 am"

    "smoeone is knocking from inside"

    jay "bro how am i inside and outside"

    $ memory_01_seen = True

    jump archive_menu

label archive_memory_02:

    "MEMORY 002 - YUNA"

    "TIMESTAMP: 03:33 AM"

    "you see yuna standing outside"

    "why is she bleeding"

    "is she fine"

    $ memory_02_seen = True

    jump archive_menu

label archive_memory_03:

    "MEMORY 003- CLASSIFIED"

    "FILE CORRUPTED"

    "TIMESTAMP: OVERWRITTEN"

    "MODIFIED BY: DIR_YUNA"

    jay "wait why does this one say edited"

    $ memory_03_seen = True

    jump archive_menu

label archive_memory_04:

    "MEMORY 004- THE ORIGINAL"

    "a video recording begins playing"

    "you see jay sitting inside a laboratory"

    "another jay walks into the room"

    jay "nah bro who cloend my entire existence"

    "the second jay looks directly at the camera"

    unknown "subject 67 was never supposed to wake up"

    "the recording suddenly stops"

    if yuna_found:
        jay "wow yuna in my bed now"
    else:
        jay "where tf is yuna anyway"

    $ memory_04_seen = True

    jump archive_menu

label memory_puzzle:

    "MEMORY RECONSTRUCTION SYSTEM"

    "four memories have been recovered"

    "one memory contains fabricated information"

    jay "bro even my memories are AI generated"

    menu:

        "memory 001 - SIGMA HOTEL":
            jump memory_wrong

        "memory 002 - YUNA":
            jump memory_wrong

        "memory 003 - CLASSIFIED":
            jump memory_correct_answer

        "memory 004 - the original":
            jump memory_wrong

label memory_correct_answer:

    $ memory_answered = True
    $ memory_correct = True

    if "Admin Perms" not in persistent.achievement:
        $ persistent.achievement.append("Admin perms")

    "CORRUPTED MEMORY IDENTIFIED"

    "MEMORY 003 WAS MANUALLY ALTERED"

    "EDITOR: DIRECTOR YUNA"

    jay "nah she got admin permissions to my brain"

    jump archive_menu

label memory_wrong:

    $ memory_answered = True
    $ memory_correct = False

    $ sanity = max(0, sanity - 10)

    "MEMORY RECONSTRUCTION FAILED"

    "WARNING: MEMORY INTEGRITY COMPORMISED"

    jay "bro i failed and exam inside my own brain"

    "a distorted voice begins laughing"

    unknown "you never learn, do you subject 67"

    jump archive_menu

label chapter_05_end:

    scene black

    if memory_correct:

        "MEMORY RECONSTRUCTION SUCCESSFUL"

        "a hidden file appears"

        "DIRECTOR YUNA - ACCESS LEVEL 67"

        jay "bro she litreally owns my brain"

        "a message appers"

        "SUBJECT 67 HAS DISCOVERED THE TRUTH"

    else:

        "MEMORY RECONSTRUCTION FAILED"

        "your vision begins glitching"

        "a familiar voice whispers"

        unknown "some memories are better left forgotten"

        jay "bro i need a factory reset"

    "suddenly the archive begins collapsing"

    "EMERGENCY SHUTDOWN INITIATED"

    "a final message appears"

    "SUBJECT 67 - LOCATION EXPOSED"

    "END OF CHAPTER 5"

    jump chapter_06
