import re
import random

# The original 3 brothers
original_html = """        <button class="planet" data-theme="Sanath" data-name="Sanath" aria-haspopup="dialog">
          <div class="planet-orb"></div>
          <div class="planet-name">Sanath</div>
          <div class="planet-tag">the eldest, the ultimate boss of the house</div>
        </button>

        <button class="planet" data-theme="Sachin" data-name="Sachin" aria-haspopup="dialog">
          <div class="planet-orb"></div>
          <div class="planet-name">Sachin</div>
          <div class="planet-tag">the one with the annoying comebacks</div>
        </button>

        <button class="planet" data-theme="Nithin" data-name="Nithin" aria-haspopup="dialog">
          <div class="planet-orb"></div>
          <div class="planet-name">Nithin</div>
          <div class="planet-tag">the superstar partner in crime</div>
        </button>"""

original_js = """      Sanath: {
        role: "to the eldest, the ultimate boss of the house",
        paragraphs: [
          "Since you're the absolute oldest, you've always acted like you own the place (and let's be honest, you still think you're my second father 😂). You set the rules, and the rest of us just had to figure out how to break them without you noticing 🤫.",
          "But jokes aside, being the eldest means you've always carried the most responsibility, and you've always made sure I was safe and protected 🛡️. You were my very first bodyguard.",
          "Consider this virtual rakhi tied 🧵! Thank you for always looking out for your little sister. You'll always be my favorite (just don't tell the other two 😉❤️)."
        ]
      },
      Sachin: {
        role: "to the one who never lets me win an argument",
        paragraphs: [
          "You have never, ever let me win an argument, and you have the most annoying comebacks ready at all times 🙄. If there was a world championship for annoying your little sister, you would definitely take home the gold 🥇.",
          "But beneath all that teasing and the 'I'm not listening' attitude, you're the one who secretly checks in 🕵️‍♂️. You're the one who makes everyone laugh when things get too serious 🤣.",
          "Here is your virtual rakhi 🪢! Next time we meet, I expect a proper gift 🎁 (and no, 'my presence is your gift' does not count this time). Love you always 🥰!"
        ]
      },
      Nithin: {
        role: "to the superstar partner in crime",
        paragraphs: [
          "Look at you posing against the wall like you're starring in a movie 📸😎! You might be the youngest of the three of you, but you definitely have the most attitude 💅.",
          "Because we're closest in age, we spent the most time fighting over the TV remote 📺, snacks 🍕, and getting each other in trouble. But even though we fight like kids, you've always acted like a big, protective older brother when it counts 🦸‍♂️.",
          "Sending you all the love and this virtual rakhi 🪢 from your favorite little sister. Keep smiling, stay out of trouble, and remember I'm always cheering for you 🎉💖!"
        ]
      }"""

# The new brothers
names = ['Rathan', 'Mithun', 'Samarth', 'Sukesh', 'Sandarshan', 'Adhu Anna', 'Pavi Anna Makkimane', 'Veera Anna', 'Sura', 'Madhu Anna', 'Manu Anna', 'Vinod Anna', 'Chinna', 'Nanda Anna', 'Pradeep Anna', 'Rithvik', 'Nadmani Pavi Anna', 'Abhi', 'Prasha Anna', 'Ravi Anna', 'Raja Anna', 'Ragu Anna', 'Santhosh Anna']

# SORT ALPHABETICALLY
names.sort()

tags = ['the amazing brother', 'the cool cousin', 'the fun one', 'always smiling']

random.seed(42)
new_html_list = []
new_js_list = []

for n in names:
    tag = random.choice(tags)
    theme = n.replace(' ', '')
    new_html_list.append(f'''
        <button class="planet" data-theme="{theme}" data-name="{n}" aria-haspopup="dialog">
          <div class="planet-orb"><div class="initial">{n[0]}</div></div>
          <div class="planet-name">{n}</div>
          <div class="planet-tag">{tag}</div>
        </button>''')
    new_js_list.append(f'''      "{n}": {{
        role: "{tag}",
        paragraphs: [
          "Happy Raksha Bandhan! Even though we might not see each other every day, the bond we share is always special.",
          "Thank you for always being such a wonderful brother and for always looking out for me. You mean so much to our family.",
          "Here is your virtual rakhi! Wishing you all the happiness and success in the world. Love you!"
        ]
      }}''')

all_html = original_html + "".join(new_html_list)
all_js = original_js + ",\n" + ",\n".join(new_js_list)

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace HTML
html_pattern = re.compile(r'<div class="orbit-field">.*?</div>\s*</section>', re.DOTALL)
html_replacement = f'<div class="orbit-field">\n{all_html}\n      </div>\n    </section>'
content = html_pattern.sub(html_replacement, content)

# Replace JS
js_pattern = re.compile(r'const letters = \{.*?\};', re.DOTALL)
js_replacement = f'const letters = {{\n{all_js}\n    }};'
content = js_pattern.sub(js_replacement, content)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Sorted alphabetically.")
