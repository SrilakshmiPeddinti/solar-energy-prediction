# Palette's Journal - Critical UX/Accessibility Learnings

This journal is a record of critical UX/accessibility learnings discovered while working on this application.

## 2025-03-03 - Custom HTML and Button Focus States in Streamlit
**Learning:** Custom Streamlit visual containers rendered via `unsafe_allow_html=True` often bypass standard design system accessibility features, and custom button styling frequently overrides the native browser/app focus outline. To maintain an accessible document outline and keyboard navigability, custom visual divs must explicitly include `role="region"` and a descriptive `aria-label` attribute, while custom button CSS styles must explicitly include `:focus-visible` rules.
**Action:** Always verify custom raw HTML or styled elements in dashboard frameworks like Streamlit, ensuring that roles, ARIA attributes, and `:focus-visible` styles are explicitly declared to prevent screen readers and keyboard-only users from missing critical interactive and informational content.
