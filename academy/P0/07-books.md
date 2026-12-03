# P0-07 — stable book-card targets

Removes hover translation and its transition; existing shadow feedback remains. Reduced-motion behavior remains respected.

Check: Kutubxona at 360/1280 px, 50/100/175% zoom, light/dark. Hover book cards near a scrolling edge. Their position must not move. Repeat with reduced motion enabled.

Validation: build passed; 25 browser assertions passed with motion enabled across 12 configurations. Tests scroll the card into view before measuring hover, so normal scrolling is not mistaken for translation.
