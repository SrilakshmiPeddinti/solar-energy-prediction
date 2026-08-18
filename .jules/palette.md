# Palette's Journal - UX & Accessibility Learnings

## 2026-03-31 - Streamlit Custom HTML Containers and Keyboard Navigation
**Learning:** Custom visual containers rendered via `unsafe_allow_html=True` in Streamlit bypass native accessibility landmarks unless explicitly wrapped with semantic HTML attributes like `role="region"` and `aria-label`. Additionally, custom-styled buttons (`.stButton button`) override default focus rings, necessitating explicit `:focus-visible` CSS rules for keyboard accessibility.
**Action:** Always include `role="region"` and `aria-label` in custom HTML components and define `:focus-visible` outline styles when customizing button CSS in Streamlit.
