path = r'K:\Personal Projects\CTRx\frontend\src\styles.css'
with open(path, 'rb') as f:
    content = f.read().decode('utf-8')

old_block = (
    "/* ==========================================================================\r\n"
    "   Footer\r\n"
    "   ========================================================================== */\r\n"
    "footer {\r\n"
    "  margin-top: 36px;\r\n"
    "  padding-top: 18px;\r\n"
    "  border-top: 1px solid var(--ink-200);\r\n"
    "  text-align: center;\r\n"
    "  font-size: 0.79rem;\r\n"
    "  line-height: 1.55;\r\n"
    "  color: var(--ink-400);\r\n"
    "}\r\n"
    "footer span { display: block; margin-top: 2px; }"
)

new_block = (
    "/* ==========================================================================\n"
    "   Footer — workspace\n"
    "   ========================================================================== */\n"
    ".ws-footer {\n"
    "  display: flex;\n"
    "  align-items: center;\n"
    "  justify-content: space-between;\n"
    "  flex-wrap: wrap;\n"
    "  gap: 10px;\n"
    "  margin-top: 48px;\n"
    "  padding: 18px 24px;\n"
    "  border-top: 1px solid var(--ink-200);\n"
    "  border-radius: 0 0 12px 12px;\n"
    "  font-size: 0.78rem;\n"
    "  color: var(--ink-400);\n"
    "}\n"
    "\n"
    ".ws-footer-brand {\n"
    "  font-weight: 600;\n"
    "  letter-spacing: .01em;\n"
    "  color: var(--ink-600, #374151);\n"
    "}\n"
    "\n"
    ".ws-footer-brand strong {\n"
    "  color: var(--teal-500, #2ea37e);\n"
    "  font-weight: 800;\n"
    "}\n"
    "\n"
    ".ws-footer-pills {\n"
    "  display: flex;\n"
    "  gap: 6px;\n"
    "  flex-wrap: wrap;\n"
    "}\n"
    "\n"
    ".ws-footer-pills span {\n"
    "  display: inline-flex;\n"
    "  align-items: center;\n"
    "  padding: 3px 10px;\n"
    "  border: 1px solid var(--ink-200);\n"
    "  border-radius: 999px;\n"
    "  font-size: .71rem;\n"
    "  font-weight: 600;\n"
    "  letter-spacing: .04em;\n"
    "  color: var(--ink-400);\n"
    "  background: var(--surface, #f8fafc);\n"
    "}\n"
    "\n"
    "@media (max-width: 600px) {\n"
    "  .ws-footer { flex-direction: column; align-items: flex-start; padding: 14px 16px; }\n"
    "}"
)

if old_block in content:
    content = content.replace(old_block, new_block)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("SUCCESS: Footer CSS replaced.")
else:
    print("NOT FOUND: could not locate the target block.")
    # Print surrounding area for diagnosis
    idx = content.find("Footer\n")
    if idx < 0:
        idx = content.find("Footer\r\n")
    print(f"'Footer' found at index: {idx}")
    if idx >= 0:
        print(repr(content[idx-50:idx+200]))
