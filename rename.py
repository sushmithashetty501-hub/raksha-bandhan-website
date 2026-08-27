with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace HTML Display and data-name
text = text.replace('data-name="Sanath"', 'data-name="Sanath Anna"')
text = text.replace('<div class="planet-name">Sanath</div>', '<div class="planet-name">Sanath Anna</div>')

text = text.replace('data-name="Sachin"', 'data-name="Sachi"')
text = text.replace('<div class="planet-name">Sachin</div>', '<div class="planet-name">Sachi</div>')

text = text.replace('data-name="Nithin"', 'data-name="Putta"')
text = text.replace('<div class="planet-name">Nithin</div>', '<div class="planet-name">Putta</div>')

# Replace JS keys
text = text.replace('      Sanath: {', '      "Sanath Anna": {')
text = text.replace('      Sachin: {', '      "Sachi": {')
text = text.replace('      Nithin: {', '      "Putta": {')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)
print('Names renamed successfully.')
