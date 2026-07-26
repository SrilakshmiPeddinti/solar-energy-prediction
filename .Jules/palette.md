# Palette's Journal

Journal of critical UX/accessibility learnings.

## 2026-07-26 - Keyboard Focus Visibility and Live Region Accessibility in Streamlit Dashboards
**Learning:**
In Streamlit dashboards, embedding custom CSS to override buttons (`.stButton button`) with custom colors and `border: none` inadvertently strips away the user agent's default keyboard focus outlines. This renders the application entirely inaccessible to keyboard-only users who rely on clear visual tracking of the active element during Tab-key navigation. Furthermore, dynamically computed predictions are displayed silently, which doesn't announce the values to screen reader users unless the content is annotated as a live region.
**Action:**
1. Always pair custom styling of interactive controls with explicit `:focus` and `:focus-visible` high-contrast outline definitions (e.g., `outline: 2px solid #FFD700 !important; outline-offset: 2px !important;`).
2. Wrap dynamic ML prediction result display cards in wrapper container tags declared with explicit accessibility landmarks: `role="status"` and `aria-live="polite"`.
