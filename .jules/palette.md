# Palette's Journal - Critical UX/a11y Learnings

## 2024-06-15 - Streamlit Custom Styling and Accessibility
**Learning:** In Streamlit apps with custom styling injected via `unsafe_allow_html=True`, visual custom-styled containers (like info cards) lack semantic structures that screen readers require. Without explicit accessibility roles and labels, these custom visual blocks are parsed as generic text without context, hindering screen reader users. Additionally, styling buttons in Streamlit with customized colors and hover transitions can easily override or obscure the browser's default focus indicators, making keyboard navigation difficult.
**Action:** Always wrap custom visual containers in semantic HTML with explicit `role="region"` and `aria-label` attributes to define their purpose. For custom-styled buttons, always include explicit `:focus-visible` CSS outline rules (e.g., using a high-contrast focus ring) so keyboard users have a visible focus indicator.
