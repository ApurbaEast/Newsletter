BITDELTA — 11 DECEMBER EDITION — FIGMA FRAME 200:38
Source date badge: 04–10 December 2026 (preserved as designed).

DELIVERABLES
newsletter.html: responsive CleverTap table HTML with inline base styling.
assets/: 25 original Figma image exports or rasterized original vectors.
preview-offline.html: self-contained browser preview ONLY, not for sending.
newsletter.txt: plain-text alternative.
links.json / link-checks.json: extracted destinations and live HTTP checks.
asset-manifest.json: source nodes, dimensions, sizes and SHA-256 checksums.
validation.json: browser and structural test results.

UPLOAD / CLEVERTAP
Unzip first. Upload the assets folder to public HTTPS hosting, preserving names.
The files have NOT been uploaded to GitHub, as you requested a ZIP to upload.
Then run: python3 prepare.py https://YOUR-HOST/PATH/assets/
Use the generated newsletter-hosted.html in CleverTap HTML Body.
The supplied newsletter.html uses local relative asset paths for the package;
those paths must be replaced before sending. Do not use temporary Figma URLs
or the offline preview's embedded data URLs in a campaign.

VERIFICATION
Inspected the exact source frame and extracted its original images/crops.
Reviewed all coin images, story, listing, calendar, post, banner and brand
assets in the rendered newsletter. Calendar and listing icons retain the original RGBA transparency with their
Figma crops; other downloaded exports are retained unchanged;
logo/social/watermark vectors were rasterized for email compatibility.
All 18 click links (17 unique) preserve the source destinations and UTM values.
7 HTTPS destinations returned 200; 7 returned 429; 2 returned 403. Mailbox untested.
Blocked checks: BitDelta home, markets, all four trading pairs, LinkedIn,
CoinGecko, and BitDelta Help. Blocked automated checks do not prove broken links.
Browser checks at 320/375/393/414/600/800px show no broken images or horizontal
overflow. At mobile widths logo and social icons share the same 20px left edge.
The 320px fallback also fits with embedded CSS removed.

LIMITATIONS
No live CleverTap campaign/inbox rendering test was performed. Send tests to
actual target clients after hosting the images. Source market statements and
event schedules were transcribed, not independently fact-checked.
The 1200px design becomes a 600px email. Mobile stacks columns and wraps text;
font fallback (Archivo to Arial/Helvetica; footer source fonts to the same
fallbacks) changes line breaks and some vertical spacing. Email clients vary
in background-image, gradient and VML support. Pixel-identical rendering in
every client cannot be guaranteed. No unsubscribe button added, as previously
requested. No click destinations were invented.
