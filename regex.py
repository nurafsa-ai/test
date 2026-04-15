import re

# text = "hello, how are you? h1 hel hell"
text = """
A quiet ocean breeze carries vivid azure hues.
Beautiful melodies rise over curious dunes.
Radiant voices echo through mountainous views.
A luminous horizon paints delicate silhouettes.
Serious poets imagine profound journeys ahead.
Mysterious echoes vibrate across golden valleys.
Adventurous minds explore unique cosmic realms.
Gracious spirits wander beyond familiar routes.
A glorious sunrise touches every silent contour.
Precious emotions arise during thoughtful solitude.
Harmonious nature inspires creative human souls.
Vast universes revolve inside curious imaginations.
Joyful melodies resonate through ancient ruins.
Cautious explorers navigate perilous routes ahead.
Ambitious dreams evolve into meaningful pursuits.
Euphoric visions illuminate boundless horizons.
""".lower()

# result = re.findall(r'\bhell\w*', text)
# print(result)


# print the words that starts with a. 
sa=re.findall(r'\ba\w*',text)
print(sa)
# print the words that starts with e.
se=re.findall(r'\be\w+',text)
print(se)
# print the words that starts with i. 
print(re.findall(r'\bi\w+',text))
# print the words that starts with o. 
print(re.findall(r'\bo\w+',text))
# print the words that starts with e. 
print(re.findall(r'\w+e\b',text))
#words ending with specific letter
#ending with a
print(re.findall(r'\w+a\b',text))
#ending with e
print(re.findall(r'\w+e\b',text))
#ending with i
print(re.findall(r'\w+i\b',text))
#ending with 0
print(re.findall(r'\w+o\b',text))
#ending with u
print(re.findall(r'\w+u\b',text))
print(re.findall(r'[a-zA-Z_]\w*',text))
phone = """
Call me at 9876543210 or 9876543210.
Office: 9123456789, backup: 9112223334 8347882822.
Random text here.
"""



# ndall(r'[8]\d{9}',phone))
number="""1234567890
 +919876543210
4567891230 7890123456-
 2345678901
 8901234567
3456789012
9012345678
 5678901234
 6789012345
 1122334455
 2233445566
 3344556677
 4455667788"""
print(re.findall(r'\+91[6-9]\d{9}',number))
# print(re.findall(r'[6]\d{9}',number))
# print(re.findall(r'[8]\d{9}',number))
# print(re.findall(r'[4]\{2}',number))
# print(re.findall(r'[5]\d{9}',number))
# print(re.findall(r'[1]\d{9}',number))
print(re.fullmatch(r'[5-9]\d{9}',number))
text = """abhi@gmail.com abhi@gmail.a www.gmail.co"""

pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

print(re.findall(pattern, text))

