label chapter_07:

    scene black

    call init_hud

    $ persistent.unlocked_chapter = max(persistent.unlocked_chapter, 7)

    "CHAPTER 07: THE UNEDITED TAPE"

    if yuna_trust > 0:
        yuna "my safe house is two blocks from here. the real memory 003 is on an offline drive"
        jay "bro using a usb stick in 2067 is crazy"
    else:
        "you reach the rooftop alone and spot an old neon sign: YUNAS ARCADE"
        jay "no way she hid a server inside an arcade"

    jump ch7_safehouse

label ch7_safehouse:

    menu:
        "check the arcade cabinets":
            "every cabinet is running a loop of room 404"
            jay "bro they turned my trauma into a high score"
            $ suspicion += 1
            jump ch7_safehouse

        "inspect the server rack":
            "67 hard drives are stacked in a row-66 of them are melted"
            $ sanity = max(0, sanity - 5)
            jump ch7_safehouse

        "open the offline drive":
            "you plug in the drive"

    "you slip inside the abondened arcade. an old CRT MONITOR hums in the back"

    if secret_file_found:
        "you encrypted file from the lab auto-unlocks the drive"
        jay "free bypass lets go"
        jump ch7_unedited_tape

    else:
        "the drive asks for decryption key"
        menu:
            "brute-force the terminal":
                $ sanity = max(0, sanity - 5)
                "static shocks your fingers as the drive cracks open"
                jump ch7_unedited_tape

            "look around the desk":
                "taped under the keyboard: Attempt 01"
                menu:
                    "type: 067":
                        $ sanity = max(0, sanity - 5)
                        "ACCESS DENIED"
                        jump ch7_safehouse
                    "type: attempt_01":
                        "DECRYPTING..."
                        jump ch7_unedited_tape

label ch7_unedited_tape:

    "MEMORY 003 - UNEDITED"

    "smoke fills the screen. original jay is holding a lighter inside the first lab"

    unknown "you burned me, jay. you burned all of us"

    "yuna runs into frame, trying to pull the hard drie out of the fire"

    jay "wait... i started the fire?"

    if yuna_trust > 0:

        yuna "you did. and i v been resetting you 67 times trying to fix what you broke"

    else:

        "a final line flashes on the monitor: SUBJECT 67 SURVIVED"

    call screen phone_text("SUBJECT 66", "come downstairs. i'm waiting by the printers")

    "end of chapter 7"

    jump chapter_08
