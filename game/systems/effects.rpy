define flash = Fade(0.1, 0.0, 0.2, Color="fffff")
define red_flash = Fade(0.1, 0.0, 0.3, Color="ff0000")

transform glitch:
    xoffset 0 yoffset 0
    linear 0.05 xoffset 8 yoffset -4
    linear 0.05 xoffset -8 yoffset 4
    linear 0.05 xoffset 4 yoffset 2
    linear 0.05 xoffset 0 yoffset 0
    repeat

screen sanity_overlay():
    zorder 90
    if sanity <= 50:
        text "SIGNAL UNSTABLE" at glitch:
            align (0.02, 0.02)
            size 22
            color "#ff3333"
