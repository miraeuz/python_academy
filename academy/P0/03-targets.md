# P0-03 — usable small controls

Copy, reset and sidebar toggle buttons have a 24 CSS px floor; lesson Run has a 32 px height floor and wraps if needed. Rem sizing still follows interface zoom. This is a minimum desktop target, not a claim of 44 px touch targets everywhere.

Check: a lesson and code exercise at 360/1280 px, 50/100/175% zoom, light/dark. Tab through copy, run, reset, collapse/reopen; labels must fit and controls remain clickable.

Validation: build passed; 157 browser assertions passed for lesson/sidebar targets across 12 configurations. Reset shares the same dimensions; its keyboard behavior is unchanged.
