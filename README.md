# Write or Lose It

A writing app for beating writer's block. Start typing, and if you stop for 5 seconds, everything you wrote disappears.

**Live demo:** https://disappearing-text-enoch.vercel.app

## Features

- A countdown bar that goes green, then yellow, then red as your grace period runs out
- Choose a 3, 5 or 10 second grace period and a word goal
- Reach your goal and your words are safe: copy them or download a .txt
- Nothing leaves your browser

## From desktop to browser

This started as a Python CustomTkinter app ([`desktop/disappearing_text.py`](desktop/disappearing_text.py)). I rebuilt it in plain HTML, CSS and JavaScript so it runs anywhere, including on phones. Run the original with `pip install customtkinter` and `python desktop/disappearing_text.py`.
