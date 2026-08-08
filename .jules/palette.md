# Palette's Journal - Critical UX & Accessibility Learnings

## 2026-08-08 - Streamlit Semantic Accessibility and Custom Styling
**Learning:** When using Streamlit, custom styles injected via `st.markdown(..., unsafe_allow_html=True)` can override standard browser/Streamlit focus behaviors. Custom-styled buttons using gradient backgrounds need explicit `:focus-visible` CSS rules to remain keyboard-navigable and accessible. Furthermore, raw HTML visual container elements (such as custom cards) must use semantic attributes like `role="region"` and explicit `aria-label` properties to preserve the accessibility tree and remain understandable to screen reader users.
**Action:** Always include `:focus-visible` rules for custom-styled buttons, and annotate custom `div` visual containers with semantic roles and aria labels when utilizing custom HTML in Streamlit.
