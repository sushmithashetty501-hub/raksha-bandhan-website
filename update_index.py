import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

with open('scratch.txt', 'r', encoding='utf-8') as f:
    scratch = f.read()

parts = scratch.split('===============')
new_buttons = parts[0].strip()
new_js = parts[1].strip()

# 1. Update HTML buttons
html_pattern = re.compile(r'(<button class="planet" data-theme="Nithin".*?</button>).*?(</div>)', re.DOTALL)
html_repl = f'\\1\n\n{new_buttons}\n\n\\2'
content = html_pattern.sub(html_repl, content)

# 2. Update JS letters
js_pattern = re.compile(r'(Nithin: \{.*?\]\n      \}),.*?(^\s*\};\s*$)', re.DOTALL | re.MULTILINE)
js_repl = f'\\1,\n{new_js}\n\\2'
content = js_pattern.sub(js_repl, content)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated index.html successfully.")
