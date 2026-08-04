# Palette's Journal

## 2026-03-05 - Streamlit Custom HTML Accessibility and Focus Indicators
**Learning:** In Streamlit applications, custom containers rendered via `st.markdown(..., unsafe_allow_html=True)` can break the accessibility tree for screen readers if they lack structural semantic attributes. Adding explicit `role="region"` and `aria-label="..."` to these custom divs preserves visual groupings in accessibility tools. Additionally, custom-styled Streamlit elements such as interactive buttons require explicit `:focus-visible` CSS rules to maintain keyboard focus indicator visibility, ensuring full keyboard navigation compliance.
**Action:** Always include ARIA roles (`role="region"`, `aria-label`) for any raw HTML rendered via `unsafe_allow_html=True`, and pair custom element styles with corresponding `:focus-visible` CSS overrides to keep focus rings accessible.
