REFRESHED FIGMA NEWSLETTER — Frame 155:32

The live frame was re-inspected. Its date badge now reads:
27 NOVEMBER - 07 DECEMBER, 2026.
Other frame layout, wording and click destinations are unchanged.

CLEVERTAP
Paste newsletter.html into HTML Body.
Paste newsletter-amp.html into AMP HTML Body. newsletter-amp.txt is the same
AMP source for copying. Keep the regular HTML fallback.
All image URLs already use your GitHub raw assets at:
https://raw.githubusercontent.com/ApurbaEast/Newsletter/main/04.12.2026/04.12.2026/assets/
Assets are also included as a local backup. preview-offline.html is a browser
preview only; do not paste its embedded images into an email campaign.

CHECKS
25 hosted assets returned 200 and match the local originals byte for byte.
18 clickable links / 17 unique destinations preserved from the design.
8 HTTP destinations returned 200, 6 returned 429 and 2 returned 403.
Blocked destinations: BitDelta home, markets and four trading pair URLs;
CoinGecko; BitDelta Help. These responses prevent independent reachability
verification, and do not establish that a link is broken. Email address untested.
Detailed results are in link-checks.json and asset-checks.json.
HTML and AMP tested at 320, 375, 393, 414 and 800 pixels: no horizontal overflow.
AMP validator: PASS, no errors or warnings. No live CleverTap or inbox test.

FIDELITY LIMITS
The 1200px frame is adapted to a 600px email with responsive table layout.
Mobile stacks columns, wraps the longer date and raises small text sizes.
Archivo falls back to Arial/Helvetica when unavailable; footer fonts also fall
back. Fonts, line wrapping, background effects and spacing can vary by email
client. Thus this is not a promise of identical pixels in every email client.
Source graphics were exported/rasterized for email; no invented destinations.
Source market prices and calendar dates have been preserved, not fact-checked.
The Bitcoin card price differs from the story price; review copy before sending.
No unsubscribe button added, preserving your previous instruction.
