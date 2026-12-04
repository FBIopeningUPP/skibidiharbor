screen chapter_select():

    tag menu

    use game_menu(_("Chapters"), scroll="viewport"):

        vbox:
            spacing 12

            for ch in range(1, 11):
                if ch <= persistent.unlocked_chapter:
                    textbutton _("Chapter [ch]") action Start("chapter_%02d" % ch)
                else:
                    text "Chapter [ch] - LOCKED" size 32
