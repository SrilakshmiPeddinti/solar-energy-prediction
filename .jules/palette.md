# Palette's Journal - Critical Learnings Only

## 2025-02-12 - Streamlit Custom HTML & Theme Synchronization
**Learning:** Streamlit apps run with custom styles can override accessible elements. Direct overrides using `unsafe_allow_html` must ensure keyboard navigability (like `:focus-visible` outline for custom items) and use proper ARIA labels.
**Action:** When adding or enhancing UI elements, ensure full screen reader (ARIA labels) and keyboard navigation support.
