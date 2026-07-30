# Palette's UX Journal 🎨

## 2025-02-18 - [Accessible Custom Containers in Streamlit]
**Learning:** In Streamlit, rendering custom visual components (like cards or metric displays) via `st.markdown(..., unsafe_allow_html=True)` bypasses Streamlit's built-in accessibility hierarchy. This results in screen readers being unable to parse the container boundaries or purpose. Using semantic HTML with explicit `role="region"` and descriptive `aria-label` tags recovers this lost semantic information.
**Action:** Always wrap custom HTML components in `div` elements defined with explicit ARIA roles and labels, and ensure overridden button classes retain proper `:focus-visible` keyboard focus outlines for keyboard navigation.
