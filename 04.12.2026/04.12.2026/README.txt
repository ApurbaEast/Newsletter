BitDelta newsletter — frame 155:32 — 01–07 December 2026

FILES
newsletter.html: responsive table email with inline base styles.
assets/: original Figma exports; supplied vectors rasterized as PNG for email.
preview-offline.html: self-contained browser preview ONLY; do not paste into CleverTap.
newsletter.txt: plain-text alternative.
links.json: all actual Figma link occurrences and node provenance.
link-checks.json: HTTP results; validation.json: layout/file checks.

CLEVERTAP SETUP
Upload every file in assets/ to a public HTTPS image host, keeping filenames.
Then run: python3 prepare.py https://YOUR-HOST/YOUR-ASSET-FOLDER/
This creates newsletter-hosted.html. Paste that file into CleverTap HTML Body.
Relative asset paths in newsletter.html are for the bundled preview and will not
load in a delivered email. The new assets have not been published to GitHub.
Use Preview & Test and send a test to your actual target email clients.

VERIFICATION AND LIMITS
Inspected exact Figma frame 155:32, using its actual copy and hyperlink targets.
18 links / 17 unique destinations match extracted design links. Eight HTTP
checks returned 200; six BitDelta URLs returned 429; CoinGecko and Help returned
403. These blocked checks do not prove the destinations are broken. Mailbox
existence and individual page content were not independently verified.
Browser rendering passed at 320, 375, 393, 414, 600 and 800 pixels with no
horizontal overflow or broken images. A version without embedded styles also
fits 320–414 pixels. Desktop, narrow mobile, story, closing and footer reviewed.
No live CleverTap or Outlook/Gmail inbox test was performed.

The 1200px Figma design is scaled to a 600px email. Mobile stacks cards and
content columns, increases small card/footer text, and wraps headings. These
are intentional readability adaptations, rather than an identical scaled image.
Archivo is used when installed, otherwise Arial/Helvetica; footer source fonts
also fall back. Line wrapping and height vary by font/client. Background art
has navy fallbacks and VML support, but client rendering can differ. Source
vectors were rasterized; source images and crops are retained.

Source editorial content is unchanged. The market card Bitcoin price and story
price differ, and the calendar contains dates before the snapshot date; review
these before sending. No destinations or market information were invented.
No unsubscribe button was added, preserving your earlier instruction.
