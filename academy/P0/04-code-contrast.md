# P0-04 — readable secondary code text

Adds --code-muted: #a9b4dd; no defined variable is renamed or has its value changed. See P0-COLOR-INVENTORY.md for the pre-change usage inventory. Code comments, gutters, placeholders, Output labels/timing/empty text and Playground hints use the token on their existing dark backgrounds.

Check: Kod maydoni at 360/1280 px, 50/100/175% zoom, light/dark. Clear the editor to inspect its placeholder, read inactive line numbers, and run an empty program to inspect empty output. Backgrounds and syntax colors other than comments remain unchanged.

Validation: build passed; 25 browser assertions passed, including gutter/hint contrast >=4.5:1 across 12 configurations. This focused fix does not certify every syntax color or every selected-text combination.
