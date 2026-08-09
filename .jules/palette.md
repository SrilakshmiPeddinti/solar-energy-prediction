## 2026-08-09 - [Streamlit CSS Focus and Role Regions]
**Learning:** Adding custom keyboard navigation support via CSS `:focus-visible` to interactive Streamlit widgets improves dynamic keyboard accessibility, and decorating `unsafe_allow_html=True` divs with explicit `role="region"` and `aria-label` is crucial for keeping screen reader compatibility in custom visual containers.
**Action:** Always implement `:focus-visible` styling alongside custom button transitions and ensure arbitrary HTML rendering includes aria semantic elements.
