"""Uji asap headless UI BeatlesFan. Jalankan dari folder aplikasi:
xvfb-run -a python tests/smoke_ui.py
WAJIB lolos sebelum rilis (py_compile tidak menangkap error properti Kivy).
"""
import os
import sys
import traceback

sys.path.insert(0, os.getcwd())
from kivy.config import Config
Config.set("graphics", "headless", "1")
Config.set("graphics", "width", "420")
Config.set("graphics", "height", "800")

try:
    import main as m
    from data import ALBUMS, SONGS

    assert len(ALBUMS) == 13, len(ALBUMS)
    assert len(SONGS) == 16, len(SONGS)
    app = m.BeatlesFanApp()
    root = app.build()
    assert len(app.album_buttons) == 13
    assert len(app.song_buttons) == 16
    assert "Please Please Me" in app.album_buttons[0].text
    assert "Let It Be" in app.album_buttons[12].text
    assert "Love Me Do" in app.song_buttons[0].text
    assert "Let It Be" in app.song_buttons[15].text
    print("DAFTAR OK: 13 album + 16 lagu")

    # Ketuk album 1 -> detail album
    app.album_buttons[0].dispatch("on_release")
    assert app.current_kind == "album" and app.current == 0
    assert "YouTube" in app.yt_button.text
    print("DETAIL ALBUM OK")

    # Tombol dengarkan membuka URL pencarian resmi (ditangkap, tidak dibuka)
    opened = []
    m.webbrowser.open = lambda url: opened.append(url)
    app.yt_button.dispatch("on_release")
    app.sp_button.dispatch("on_release")
    assert opened[0].startswith("https://www.youtube.com/results?"), opened
    assert "The+Beatles" in opened[0] and "Please" in opened[0], opened
    assert opened[1].startswith("https://open.spotify.com/search/"), opened
    print("TOMBOL DENGARKAN OK:", opened[0][:60])

    # Kembali -> lagu terkenal -> detail + favorit dua arah
    app.back_button.dispatch("on_release")
    assert len(app.song_buttons) == 16
    app.song_buttons[4].dispatch("on_release")  # Yesterday
    assert app.current_kind == "song" and app.current == 4
    before = "Yesterday" in app.favorites
    app.fav_button.dispatch("on_release")
    assert ("Yesterday" in app.favorites) != before
    app.fav_button.dispatch("on_release")
    assert ("Yesterday" in app.favorites) == before
    print("DETAIL LAGU + FAVORIT OK")

    # Tentang: label tidak resmi tampil
    app.back_button.dispatch("on_release")
    app.about_button.dispatch("on_release")
    assert app.current_kind == "about"
    print("TENTANG OK")

    # Screenshot headless daftar untuk verifikasi layout
    app.back_button.dispatch("on_release")
    from kivy.base import EventLoop
    from kivy.core.window import Window
    Window.add_widget(root)
    for _ in range(10):
        EventLoop.idle()
    Window.screenshot(name="screenshot-daftar.png")
    print("SCREENSHOT OK")
except Exception:
    traceback.print_exc()
    print("SMOKE FAIL")
    sys.exit(1)
print("SMOKE OK")
