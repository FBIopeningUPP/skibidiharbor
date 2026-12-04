label chapter_10:

    scene black

    "CHAPTER 10: ATTEMPT 68"

    "3... 2... 1..."

    if sanity <= 30:
        jump ending_glitch
    elif memory_correct and reset_stopped and yuna_trust <= 0:
        jump ending_true
    elif yuna_trust > 0:
        jump ending_yuna
    else:
        jump ending_agents
label ending_glitch:
    "ERROR: SANITY CRITICAL"
    jay "bro i can see the renpy script file"
    unknown "simulation corrupted. shutting down skibidi harbor"
    "ENDING 4: BRAINROT SINGULARITY"
    return
label ending_true:
    "you smash the rest core. the 3d printers go dead"
    jay "no more attempts. i'm out"
    "sunlight hits skibidi harbor for the first time"
    "ENDING 1: BREAK THE LOOP"
    return
label ending_yuna:
    yuna "you staed, jay"
    jay "someone needs to keep an eye on you director"
    "attempt 68 boots up and thsi time, you both remember"
    "ENDING 2: FOREVER 67"
    return
label ending_agents:
    unknown "subject 67 retired. booking subject 68"
    jay "bro i didnt even get a severagne package"
    "evenrthing fades to static"
    "ENDING 3: SYSTEM REBOOT"
    return
