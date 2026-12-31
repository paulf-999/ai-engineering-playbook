# 🧱 Markdown Style

**Purpose:** how headings, lists and tables are laid out, so every page scans the same way. It's a preference, installed only with `make install PREFERENCES=1`.

These rules cover markdown docs, while chat replies follow [`claude_output_format.md`](../../always_on/02_preferences/claude_output_format.md).

## 🪜 Page Structure

- 🥇 **Answer First:** open with the answer, and put detail lower down or on a child page.
- 🔗 **File Links:** link each file a page names, the first time it appears.
- 🖼️ **Mock-Up First:** before restructuring a page, show its headings, table columns and two sample rows, and wait for a yes before editing.
- 🗣️ **Plain Names:** say what an internal thing does the first time you name it, such as "the done checks hook, which makes Claude run the tests before finishing", but don't explain basics such as "repo".
- 🏷️ **Proposals:** call a rule or feature current only if it's on `main`, and label anything else a proposal.

## 😀 Emojis

- ✅ **Give One To:** each heading, each top-level bullet in a rule or definition list and each table body row, in its first cell, before the bullet's first word.
- 🚫 **Give None To:** header rows, child bullets, plain lists, numbered steps and pointer bullets such as "Read on Demand".

## 🔢 Lists and Tables

- 5️⃣ **Five at most:** keep a bulleted list to 5 top-level items, though numbered steps can run longer.
- 📋 **Lead-In:** open a list with a sentence saying what the items are, unless the heading already says so.
- 🧮 **Tables:** use one when two or more items share the same fields, and keep each cell to one point in 25 words or fewer.
- 📐 **Slim Tables:** use as few columns as the reader needs, and say what a blank cell means.
- 📊 **Summary First:** when asked for a table, give a short summary one, then offer the full listing.

## 📞 Called By

This rule is invoked by [`rules/always_on/02_preferences/claude_writing_style.md`](../../always_on/02_preferences/claude_writing_style.md), before writing or restructuring a markdown doc.
