# P0-01 — scope sidebar styles

Navigation-only global selectors now target `.academy-sidebar`; the Playground output column is `.playground-output`. No palette or application behavior changed.

Check: open Kod maydoni at widths 360 and 1280, zoom 50/100/175, both themes. The input/output column must have no sidebar blur, navigation padding or full-width navigation rules. Open/close the course menu and confirm its appearance is retained.

Validation: build passed; 25 browser assertions passed across those configurations (no navigation blur or padding leaked into the workspace; no page errors).
