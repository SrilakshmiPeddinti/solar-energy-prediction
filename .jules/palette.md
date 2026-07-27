# Palette's Journal 🎨

## 2025-07-27 - [Leveraging Streamlit Built-in Tooltips for Accessible Widgets]
**Learning:** In highly automated frontends like Streamlit, injecting raw HTML or custom CSS/JS for tooltips is brittle and often ignored by screen readers or causes layout shifts. Using built-in parameters like `help` on interactive widgets (`st.slider`, `st.selectbox`, `st.metric`) seamlessly attaches accessible ARIA-compliant descriptions to elements, enhancing usability and screen reader support out of the box.
**Action:** Always prefer native framework-supported description and tooltip properties over custom markup when working with rigid Python UI frameworks like Streamlit.
