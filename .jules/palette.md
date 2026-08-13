## 2026-08-13 - Streamlit Accessibility Enhancements
**Learning:** Custom Streamlit visual containers rendered via `unsafe_allow_html=True` must include semantic HTML with explicit `role="region"` and `aria-label` to preserve accessibility hierarchy, while custom-styled buttons require `:focus-visible` CSS rules to ensure keyboard focus states remain visible.
**Action:** Always include semantic layout wrappers and clear focus indicators when embedding custom HTML elements or styling components via CSS overrides in Streamlit apps.
