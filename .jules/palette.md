## 2024-06-26 - Add baseline focus indicators
**Learning:** Custom vanilla applications relying on CSS resets often lack built-in focus indicators for standard interactive elements (like buttons and inputs), making them completely inaccessible to keyboard users unless explicitly defined.
**Action:** Always add a global `:focus-visible` rule targeting standard interactive elements (`button:focus-visible, a:focus-visible, input:focus-visible, textarea:focus-visible`) to establish baseline keyboard accessibility.
