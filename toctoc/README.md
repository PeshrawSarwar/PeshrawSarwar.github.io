Run: open `prototype/index.html` in a browser. Single file, no build. Needs internet for fonts and map tiles; falls back to a drawn map offline.

Toc Toc prototype (Luis), current concept: weekly volunteering in four categories (company and walks, shopping and errands, technology help, household help). A volunteer picks one fixed weekly slot with an older neighbour on a map; older people or relatives ask for weekly help. Demo only, nothing is saved.

`promo.html` is a 30-second animated film in one continuous shot: a camera moves over a map, a tap takes the slot, Lea walks to Madeleine, toc toc, more pairs light up (loops). `promo-slides.html` is the earlier scene-by-scene cut. Open it full screen, press `h` to hide the buttons and Space to restart, then record the screen for the video teaser. `promo-clicks.html` is the first, rougher cut.

Older versions kept for reference: `marketplace.html`, `subscription.html`, `with-demo.html`, `detailed.html`.

`pitch.html` is the pitch deck: eight slides, about four minutes. Arrow keys or click to move, `N` shows the speaker notes, `P` prints to PDF (one slide per page).

Guided demo for screen recording, on the real page: open `index.html#demo-ask` (a relative asks for weekly help, about 35 s) or `index.html#demo-visit` (a neighbour picks a slot and signs up, about 25 s). A touch point glides, clicks and types by itself. Reload the page to run it again.

Videos for the deck live in `prototype/media/` (not in git): `teaser.mp4`, `demo-ask.mp4`, `demo-visit.mp4`. The deck plays the teaser on its first slide and both demos side by side on slide 6.

QR code: once the site is online, run `python3 prototype/qr.py https://THE-ADDRESS`. It puts the QR code in the corner of every slide and large on the last one.
