# 🧱 Markdown Style

**Purpose:** how headings, lists and tables are laid out, so every page scans the same way. It's a preference, left out with `make install PREFERENCES=0`.

These rules cover markdown docs, while chat replies follow [`claude_output_format.md`](../../always_on/02_preferences/claude_output_format.md).

## 🪜 Page Structure

- 🥇 **Answer First:** open with the answer, and put detail lower down or on a child page.
- 🔗 **File Links:** link each file a page names, the first time it appears.

## 😀 Emojis

- ✅ **Give One To:** each heading, each top-level bullet in a rule or definition list and each table body row, in its first cell, before the bullet's first word.
- 🚫 **Give None To:** header rows, child bullets, plain lists, numbered steps and pointer bullets such as "Read on Demand".

## 🔢 Lists and Tables

- 5️⃣ **Five at most:** keep a bulleted list to 5 top-level items, though numbered steps can run longer.
- 📋 **Lead-In:** open a list with a sentence saying what the items are, unless the heading already says so.
- 🧮 **Tables:** use one when two or more items share the same fields, and keep each cell to one point in 25 words or fewer.

## 📞 Called By

This rule is invoked by [`rules/always_on/02_preferences/claude_writing_style.md`](../../always_on/02_preferences/claude_writing_style.md), before writing or restructuring a markdown doc.
