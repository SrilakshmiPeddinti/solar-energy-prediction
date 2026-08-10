# Palette Journal - Critical learnings only

## 2026-08-10 - Custom Streamlit Containers & Button Keyboard Accessibility
**Learning:** Custom Streamlit visual containers rendered via `unsafe_allow_html=True` must include semantic HTML with explicit `role="region"` and `aria-label` to preserve accessibility hierarchy, while custom-styled buttons require `:focus-visible` CSS rules to ensure keyboard focus states remain visible.
**Action:** When overriding default Streamlit styles or injecting custom HTML containers, always append `role="region"` and `aria-label` to container divs and declare `:focus-visible` rules for custom-styled buttons.
