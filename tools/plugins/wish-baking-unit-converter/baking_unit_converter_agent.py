"""Baking unit converter: cups, spoons, grams, ounces, sticks, oven heat and pan sizes.

Weights per cup are typical published baking weights, so a cup-to-gram answer
is always called "about". Everything runs offline.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/baking_unit_converter",
    "version": "1.0.0",
    "display_name": "Baking Unit Converter",
    "description": "Converts baking amounts between cups, spoons, sticks, grams, ounces and ml by ingredient, plus oven temperatures and pan sizes.",
    "author": "Wish Well (RAR)",
    "tags": ["baking", "cooking", "units", "converter", "kitchen"],
    "category": "general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import os
import re
from fractions import Fraction
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                self.name, self.metadata = name, metadata or {}

HELP = ('I convert baking measures, like 2 cups of flour to grams, 350°F to Celsius, '
        'tablespoons to cups, or a 9 inch pan to cm.')

TSP = 4.92892159375  # ml in a US teaspoon
VOLUME = {'tsp': TSP, 'tbsp': TSP * 3, 'cup': TSP * 48, 'floz': TSP * 6, 'pint': TSP * 96,
          'quart': TSP * 192, 'gallon': TSP * 768, 'ml': 1.0, 'cl': 10.0, 'dl': 100.0,
          'l': 1000.0, 'dessert': 10.0, 'pinch': TSP / 16, 'dash': TSP / 8}
MASS = {'g': 1.0, 'kg': 1000.0, 'oz': 28.349523125, 'lb': 453.59237, 'stick': 113.3980925,
        'egg': 50.0, 'white': 33.0, 'yolk': 17.0, 'packet': 7.0}
NAMES = {'tsp': 'teaspoon', 'tbsp': 'tablespoon', 'cup': 'cup', 'floz': 'fluid ounce', 'pint': 'pint',
         'quart': 'quart', 'gallon': 'gallon', 'l': 'liter', 'dessert': 'dessertspoon', 'g': 'gram',
         'kg': 'kilogram', 'oz': 'ounce', 'lb': 'pound', 'stick': 'stick', 'egg': 'large egg',
         'white': 'large egg white', 'yolk': 'large egg yolk', 'packet': 'packet', 'dash': 'dash',
         'pinch': 'pinch'}
PLURAL = {'dash': 'dashes', 'pinch': 'pinches'}
DECIMAL = ('g', 'kg', 'oz', 'lb', 'floz', 'ml', 'cl', 'dl', 'l')
COUNTED = ('egg', 'white', 'yolk', 'packet')

ALIASES = [
    (r'fluid ounces?|fluid oz|fl ?oz|fl ounces?', 'floz'),
    (r'dessert ?spoons?|dsp', 'dessert'),
    (r'table ?spoons?|tbsps?|tbls?|tbs', 'tbsp'),
    (r'tea ?spoons?|tsps?', 'tsp'),
    (r'cups?|c', 'cup'),
    (r'milli ?lit(?:er|re)s?|mls?|ccs?', 'ml'),
    (r'centilit(?:er|re)s?|cl', 'cl'),
    (r'decilit(?:er|re)s?|dl', 'dl'),
    (r'lit(?:er|re)s?|l', 'l'),
    (r'pints?|pt', 'pint'), (r'quarts?|qts?', 'quart'), (r'gallons?|gal', 'gallon'),
    (r'kilograms?|kilos?|kgs?', 'kg'),
    (r'grams?|grammes?|gms?|gr|g', 'g'),
    (r'ounces?|ozs?', 'oz'), (r'pounds?|lbs?', 'lb'), (r'sticks?', 'stick'),
    (r'pinch(?:es)?', 'pinch'), (r'dash(?:es)?', 'dash'),
    (r'egg whites?', 'white'), (r'egg yolks?', 'yolk'), (r'eggs?', 'egg'),
    (r'packets?|sachets?|envelopes?', 'packet'),
]
U = '(?:' + '|'.join(p for p, _ in ALIASES) + ')(?![a-z])'
NUM = r'(?:\d+\s+\d+/\d+|\d+/\d+|\d*\.\d+|\d+)'
QTY = re.compile(r'(?<![\d./])(' + NUM + r')\s*(' + U + ')')
BARE = re.compile(r'(?<![a-z0-9/])(' + U + ')')

# label | grams in one US cup | the words people use
FOODS = '''
all-purpose flour|120|flour,all purpose flour,plain flour,ap flour,white flour,00 flour
bread flour|120|bread flour,strong flour
cake flour|120|cake flour,pastry flour
self-rising flour|113|self rising flour,self raising flour
whole wheat flour|113|whole wheat flour,wholemeal flour,wheat flour,wholewheat flour
almond flour|96|almond flour,almond meal,ground almond
coconut flour|128|coconut flour
rye flour|106|rye flour
rice flour|142|rice flour
oat flour|92|oat flour
spelt flour|99|spelt flour
buckwheat flour|120|buckwheat flour
gluten-free flour|148|gluten free flour
semolina|163|semolina
cornmeal|138|cornmeal,corn meal,polenta
cornstarch|112|cornstarch,corn starch,cornflour,corn flour
tapioca starch|113|tapioca starch,tapioca flour
granulated sugar|200|sugar,white sugar,granulated sugar,cane sugar
caster sugar|200|caster sugar,castor sugar,superfine sugar
packed brown sugar|213|brown sugar,light brown sugar,dark brown sugar,packed brown sugar
powdered sugar|113|powdered sugar,icing sugar,confectioners sugar,confectioner sugar
raw sugar|180|raw sugar,turbinado sugar,demerara sugar
coconut sugar|154|coconut sugar
butter|226.796185|butter
margarine|226.796185|margarine
shortening|190|shortening,crisco
lard|205|lard
oil|218|oil,vegetable oil,canola oil,sunflower oil
olive oil|216|olive oil
coconut oil|218|coconut oil
water|237|water
milk|244|milk,whole milk,skim milk
buttermilk|245|buttermilk
heavy cream|238|cream,heavy cream,whipping cream,heavy whipping cream,double cream,single cream
half-and-half|242|halfandhalf
plant milk|240|almond milk,oat milk,soy milk,coconut milk
lemon juice|244|lemon juice,lime juice,orange juice,juice
vinegar|239|vinegar
sour cream|230|sour cream,creme fraiche
yogurt|245|yogurt,yoghurt,greek yogurt,greek yoghurt
cream cheese|230|cream cheese,mascarpone
ricotta|246|ricotta
condensed milk|306|condensed milk,sweetened condensed milk
evaporated milk|252|evaporated milk
milk powder|120|milk powder,powdered milk,dry milk
honey|340|honey
maple syrup|315|maple syrup
corn syrup|328|corn syrup
golden syrup|340|golden syrup,agave,agave syrup
molasses|337|molasses,treacle
cocoa powder|85|cocoa powder,cocoa,cacao powder
chocolate chips|170|chocolate chip,choc chip,milk chocolate chip,white chocolate chip,dark chocolate chip
chopped chocolate|170|chocolate,milk chocolate,dark chocolate,white chocolate
baking soda|221|baking soda,bicarbonate of soda,bicarb,bicarb soda
baking powder|221|baking powder
table salt|288|salt,table salt,fine sea salt,sea salt
kosher salt|135|kosher salt
cream of tartar|163|cream of tartar
dry yeast|149|yeast,dry yeast,active dry yeast,instant yeast
fresh yeast|136|fresh yeast
powdered gelatin|149|gelatin,gelatine
vanilla extract|208|vanilla,vanilla extract,vanilla essence
cinnamon|125|cinnamon
ground ginger|86|ginger
ground nutmeg|106|nutmeg
rolled oats|90|oats,rolled oats,oatmeal,quick oats,porridge oats
rice|185|rice
quinoa|170|quinoa
breadcrumbs|108|breadcrumb,bread crumb
panko|50|panko
graham cracker crumbs|100|graham cracker crumb,cookie crumb,biscuit crumb
almonds|143|almond
sliced almonds|90|sliced almond,flaked almond
chopped walnuts|113|walnut,nut
chopped pecans|109|pecan
hazelnuts|135|hazelnut
peanuts|146|peanut
cashews|130|cashew
pistachios|120|pistachio
raisins|149|raisin,sultana,currant
dried cranberries|120|dried cranberry,dried cranberrie,craisin
chopped dates|149|date
shredded coconut|85|coconut,shredded coconut,desiccated coconut,coconut flake
peanut butter|258|peanut butter,almond butter,nut butter
chocolate hazelnut spread|296|nutella
jam|320|jam,jelly,preserves
applesauce|244|applesauce,apple sauce
pumpkin puree|240|pumpkin puree,pumpkin,canned pumpkin
mashed banana|225|mashed banana,banana
blueberries|148|blueberry,blueberrie
raspberries|123|raspberry,raspberrie
sliced strawberries|166|strawberry,strawberrie
grated carrot|110|carrot
chopped apple|120|apple
shredded cheese|113|cheese,cheddar,mozzarella
grated parmesan|100|parmesan
mini marshmallows|50|marshmallow,mini marshmallow
chia seeds|160|chia seed,chia
ground flaxseed|104|flaxseed,ground flax,flax
poppy seeds|140|poppy seed
egg|243|egg,beaten egg
egg white|243|egg white
egg yolk|243|egg yolk
'''
GRAMS, FOOD_WORDS = {}, {}
for _row in FOODS.strip().splitlines():
    _label, _grams, _words = _row.split('|')
    GRAMS[_label] = float(_grams)
    for _word in _words.split(','):
        FOOD_WORDS[_word] = _label
# Longest first, so "peanut butter" is never read as "butter".
FOOD_RE = re.compile(r'\b(' + '|'.join(sorted(FOOD_WORDS, key=len, reverse=True)) + r')(?:s|es)?\b')
# Pourable things: for these, plain "ounces" means fluid ounces.
THIN = {'water', 'milk', 'buttermilk', 'heavy cream', 'half-and-half', 'plant milk', 'lemon juice',
        'vinegar', 'oil', 'olive oil', 'vanilla extract'}

GLYPHS = {'½': '1/2', '⅓': '1/3', '⅔': '2/3', '¼': '1/4', '¾': '3/4', '⅛': '1/8', '⅜': '3/8',
          '⅝': '5/8', '⅞': '7/8'}
WORDS = {w: i for i, w in enumerate(
    'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen '
    'sixteen seventeen eighteen nineteen'.split())}
WORDS.update({w: 10 * (i + 2) for i, w in enumerate(
    'twenty thirty forty fifty sixty seventy eighty ninety'.split())})
W = '(?:' + '|'.join(sorted(list(WORDS) + ['hundred', 'thousand'], key=len, reverse=True)) + ')'
PARTS = {'hal': 2, 'thi': 3, 'qua': 4, 'fou': 4, 'eig': 8}
PART = r'(half|halves|thirds?|quarters?|fourths?|eighths?)'

# Oven settings that recipes print, as (other scale, gas mark).
F_DIAL = {225: (110, '1/4'), 250: (120, '1/2'), 275: (140, '1'), 300: (150, '2'), 325: (160, '3'),
          350: (180, '4'), 375: (190, '5'), 400: (200, '6'), 425: (220, '7'), 450: (230, '8'), 475: (240, '9')}
C_DIAL = {c: (f, m) for f, (c, m) in F_DIAL.items()}
C_DIAL[170] = (325, '3')


def say_number(match):
    total = 0
    for word in re.findall('[a-z]+', match.group(0)):
        if word in ('hundred', 'thousand'):
            total = max(total, 1) * (100 if word == 'hundred' else 1000)
        elif word in WORDS:
            n = WORDS[word]
            # "three fifty" is how people say 350.
            total = total * 100 + n if 0 < total < 10 and n >= 10 else total + n
    return str(total)


def value(text):
    return float(sum(Fraction(p) for p in text.split()))


def unit_of(text):
    for pattern, unit in ALIASES:
        if re.fullmatch(pattern, text):
            return unit
    return None


def normalize(raw):
    """Turn spoken or typed wording into digits and units; also find scaling and cup type."""
    s = str(raw)
    for glyph, plain in GLYPHS.items():
        s = s.replace(glyph, ' ' + plain + ' ')
    for old, new in (('⁄', '/'), ('’', ''), ("'", ''), ('”', '"'), ('“', '"'), ('–', '-'), ('×', 'x'), ('º', '°')):
        s = s.replace(old, new)
    # In recipes a capital T is a tablespoon and a small t is a teaspoon.
    s = re.sub(r'(\d)\s*T\b', r'\1 tbsp', s)
    s = re.sub(r'(\d)\s*t\b', r'\1 tsp', s).lower()
    s = re.sub(r'(\d),(\d{3})\b', r'\1\2', s)
    s = re.sub(r'(\d),(\d)', r'\1.\2', s)
    s = re.sub(r'(\d)\s*-\s*(\d+/\d)', r'\1 \2', s)
    s = re.sub(r'(?<=[a-z0-9])-(?=[a-z])', ' ', s)
    s = re.sub(r'\b(tsp|tbsp|tbs|oz|fl|lbs?|c|g|ml|qt|pt)\.', r'\1 ', s)
    s = re.sub(r'(cup|spoon)s?fuls?\b', r'\1', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = s.replace('half and half', 'halfandhalf').replace('pound cake', 'cake')
    s = re.sub(r'\ba (?=hundred|thousand)', 'one ', s)
    s = re.sub(r'\ba couple(?: of)?\b', '2', s)
    s = re.sub(r'\b' + W + r'(?:(?:(?<=hundred) and |\s+)' + W + r')*\b', say_number, s)
    s = re.sub(r'\b(\d+) point (\d+)', r'\1.\2', s)
    ctx = {'size': dict(VOLUME, **MASS), 'factor': 1.0, 'metric_cup': False}
    if re.search(r'\b(?:metric|australian|aussie|uk|british) (?:cup|table|tbsp)|\b250 ?ml cup', s):
        ctx['size']['cup'], ctx['metric_cup'] = 250.0, True
        if re.search('australian|aussie', s):
            ctx['size']['tbsp'] = 20.0
        s = re.sub(r'\b(?:metric|australian|aussie|uk|british|250 ?ml) (?=cup|table|tbsp)', '', s)
    if re.search(r'\b(?:uk|british|imperial) (?:pint|gallon|quart|fl)', s):
        ctx['size'].update(floz=28.4130625, pint=568.26125, quart=1136.5225, gallon=4546.09)
        s = re.sub(r'\b(?:uk|british|imperial) (?=pint|gallon|quart|fl)', '', s)
    s = re.sub(r'\b(?:us|american|level|heaping|heaped|scant|rounded|full|whole|packed|large|medium) (?=' + U + ')', '', s)
    s = re.sub(r'\bwithout (?:an? |my |any )?(?:measuring )?(?:' + U + ')', ' ', s)
    s = re.sub(r'\b(?:only have|only got|only own|using|with) (?:an? |my )(?=' + U + ')', ' in ', s)
    s = re.sub(r'\bmeasuring (?:cups?|spoons?)\b', ' ', s)

    def over(word):
        return '/' + str(PARTS[word[:3]])
    s = re.sub(r'\b(\d+) and (?:an? )?' + PART + r'\b', lambda m: m.group(1) + ' 1' + over(m.group(2)), s)
    s = re.sub(r'\b(\d+) ' + PART + r'\b', lambda m: m.group(1) + over(m.group(2)), s)
    s = re.sub(r'\b(\d+) and (\d+/\d+)', r'\1 \2', s)
    # "a cup and a half", but not "a cup and half a teaspoon"
    s = re.sub(r'\b(an?|\d+) (' + U + r') and (?:an? )?' + PART + r'\b(?! (?:of )?(?:an? )?' + U + ')',
               lambda m: ('1' if m.group(1)[0] == 'a' else m.group(1)) + ' 1' + over(m.group(3)) + ' ' + m.group(2), s)

    # Scaling: "half of 3/4 cup", "double 2/3 cup", "3 times 1/4 cup"
    def scale(pattern, amount):
        nonlocal s
        m = re.search(pattern, s)
        if m and ctx['factor'] == 1.0:
            ctx['factor'] = amount(m)
            s = s[:m.start()] + ' ' + s[m.end():]
    scale(r'\b(\d+/\d+) of (?:an? |the |my )?(?=\d)', lambda m: value(m.group(1)))
    scale(r'\b(?:an? )?(half|third|quarter|fourth)(?: of)?(?: an?| the| my)? (?=\d)',
          lambda m: 1.0 / PARTS[m.group(1)[:3]])
    scale(r'(?<![\d./])(' + NUM + r') ?(?:times|x) (?=' + NUM + r'\s*' + U + ')', lambda m: value(m.group(1)))
    scale(r'\b(?:times|multiplied by) (' + NUM + ')', lambda m: value(m.group(1)))
    scale(r'\bdivided by (' + NUM + ')', lambda m: 1.0 / value(m.group(1)))
    scale(r'\b(?:halve|halved|halving|cut in half|in half|half(?: of)?(?: an?| the| my| this)? (?:recipe|batch))\b',
          lambda m: 0.5)
    scale(r'\b(?:double|doubled|doubling|twice)\b(?! cream)', lambda m: 2.0)
    scale(r'\btripl(?:e|ed|ing)\b', lambda m: 3.0)

    s = re.sub(r'\b(?:an? )?(half|third|quarter|fourth|eighth) (?:of )?(?:an? |1 )?(?=' + U + ')',
               lambda m: '1' + over(m.group(1)) + ' ', s)
    s = re.sub(r'(\d/\d+) of (?:an? |1 )?(?=' + U + ')', r'\1 ', s)
    s = re.sub(r'\b(?:an?|per|each) (?=' + U + ')', '1 ', s)
    # "2-3 cups" is answered for both ends.
    s = re.sub(r'(?<![\d./])(' + NUM + r')\s*(?:-|to|or)\s*(' + NUM + r')\s*(' + U + ')', r'\1 \3, \2 \3', s)
    return s, ctx


def frac_text(x):
    """Kitchen fractions such as 1 2/3; decimals when no fraction is close."""
    if x < 0.1:
        steps = ('0', '1/16', '1/8')
    elif x < 10:
        steps = ('0', '1/8', '1/4', '1/3', '3/8', '1/2', '5/8', '2/3', '3/4', '7/8', '1')
    else:
        steps = ('0', '1/4', '1/3', '1/2', '2/3', '3/4', '1')
    whole = int(x)
    best = min(steps, key=lambda f: abs(float(Fraction(f)) - (x - whole)))
    near = whole + float(Fraction(best))
    if near == 0 or abs(near - x) > 0.03 * x:
        near = round(x, 2) or round(x, 4)
        return '{:g}'.format(near), near
    if best in ('0', '1'):
        return '{:,}'.format(int(near)), near
    return (str(whole) + ' ' if whole else '') + best, near


def fmt(v, unit):
    """Return (text, exact) for an amount in a unit."""
    if unit in DECIMAL:
        if unit in ('g', 'ml'):
            near = round(v) if v >= 10 or abs(v - round(v)) <= 0.02 * v else round(v, 1 if v >= 1 else 2)
        else:
            near = round(v, 1 if unit in ('oz', 'floz') and v >= 1 else 2)
        text = '{:,}'.format(int(near)) if near == int(near) else '{:,}'.format(near)
        one = near == 1
    else:
        text, near = frac_text(v)
        one = near <= 1
    name = NAMES.get(unit, unit)
    if unit in NAMES and not one:
        name = PLURAL.get(unit, name + 's')
    return text + ' ' + name, abs(near - v) <= 1e-4 * max(v, 1e-9)


def breakdown(ml):
    """Say a volume with real measuring cups and spoons ('' when it is too small)."""
    q = round(ml / TSP * 4)  # quarter teaspoons, 192 to the cup
    if q > 48:
        q = round(q / 4) * 4
    whole, rest = divmod(q, 192)
    take = 0
    fits = [n for n in (144, 128, 96, 64, 48) if n <= rest]
    if fits:
        # Prefer the cup size that leaves whole tablespoons.
        take = min(fits, key=lambda n: (0 if rest == n else 1 if (rest - n) % 12 == 0 else 2, -n))
        rest -= take
    spoons, quarters = divmod(rest, 12)
    return ' + '.join(fmt(amount, unit)[0] for amount, unit in (
        (whole + take / 192, 'cup'), (spoons, 'tbsp'), (quarters / 4, 'tsp')) if amount)


def in_spoons(ml, said):
    """The breakdown in brackets, unless it only repeats what was said."""
    extra = breakdown(ml)
    return ' (' + extra + ')' if extra and not said.startswith(extra) else ''


def temperatures(s):
    """Answer oven temperatures; return the lines and the text left over."""
    s = re.sub(r'(\d{2,3})\s*-\s*(\d{2,3})\s*(?:°|degrees?)?\s*(fahrenheit|celsius|f|c)\b', r'\1 \3, \2 \3', s)
    deg = (r'(?<![\d./])(\d+(?:\.\d+)?)\s*(?:°|degrees?|deg)?\s*(fan|convection)?\s*'
           r'(fahrenheit|farenheit|celsius|celcius|centigrade|f|c)\b(\s*(?:fan|convection))?')
    found, spans = [], []
    for m in re.finditer(r'\b(?:gas mark|gas|mark)\s*(\d+/\d+|\d+)\b', s):
        found.append((m.group(1), 'gas', False))
        spans.append(m.span())
    for m in re.finditer(deg, s):
        v = float(m.group(1))
        # "2 c flour" means cups, but "27 c in fahrenheit" is dough-proofing heat.
        if m.group(3) == 'c' and (v < 15 or v < 30 and not re.search(r'°|deg|fahrenheit|farenheit|temp|\bf\b', s)):
            continue
        found.append((v, 'f' if m.group(3)[0] == 'f' else 'c', bool(m.group(2) or m.group(4))))
        spans.append(m.span())
    guess = None
    if not found:
        guess = re.search(r'(?<![\d./])(\d{2,3})\s*(?:°|degrees?|deg\b)\s*(fan|convection)?', s)
        if not guess and not QTY.search(s) and re.search(
                r'celsius|celcius|centigrade|fahrenheit|farenheit|oven|gas mark|\bfan\b|convection|\btemp'
                r'|\b(?:bake|baking|preheat)\b.*\b(?:at|to)\b', s):
            guess = re.search(r'(?<![\d./])([1-5]\d\d)\b\s*(fan|convection)?', s)
        if guess:
            spans.append(guess.span())
    if not spans:
        return [], s
    rest = s
    for a, b in spans:
        rest = rest[:a] + ' ' * (b - a) + rest[b:]
    want_f = bool(re.search(r'fahrenheit|farenheit|\bf\b', rest))
    want_c = bool(re.search(r'celsius|celcius|centigrade|\bc\b', rest))
    want_gas = 'gas' in rest
    want_fan = bool(re.search(r'\bfan\b|convection|air fryer', rest))
    if guess:
        v = float(guess.group(1))
        scale = 'f' if want_c and not want_f else 'c' if want_f and not want_c else 'f' if v >= 275 else 'c'
        found.append((v, scale, bool(guess.group(2))))
    lines = []
    for v, scale, fan in found:
        if scale == 'gas':
            row = [(f, c) for f, (c, mark) in F_DIAL.items() if mark == v]
            if not row:
                lines.append('Gas marks run from 1/4 to 9, so I have no temperature for gas mark ' + v + '.')
                continue
            f, c = row[0]
            if v == '3':
                c = 170  # the usual printed setting for this mark
            lines.append('Gas mark {} is about {}°C or {}°F.'.format(v, c, f))
            if want_fan:
                lines.append('In a fan oven, use about {}°C.'.format(c - 20))
            continue
        me, other = ('°F', '°C') if scale == 'f' else ('°C', '°F')
        lead = '{:g}{}'.format(v, me)
        if fan:
            # A fan oven cooks like a regular oven about 20°C (25°F) hotter.
            v += 25 if scale == 'f' else 20
            lead += ' in a fan oven is like {:g}{} in a regular oven. That'.format(v, me)
        out = (v - 32) * 5 / 9 if scale == 'f' else v * 9 / 5 + 32
        row = (F_DIAL if scale == 'f' else C_DIAL).get(int(v) if v == int(v) else None)
        degrees_f = v if scale == 'f' else out
        mark = row[1] if row else F_DIAL[min(F_DIAL, key=lambda f: abs(f - degrees_f))][1]
        line = '{} is {}{}'.format(lead, round(out), other)
        if row and row[0] != round(out):
            line += ', which recipes usually round to {}{}'.format(row[0], other)
        if want_gas or row:
            line += ' (gas mark {})'.format(mark) if row else ' (closest to gas mark {})'.format(mark)
        lines.append(line + '.')
        if want_fan and not fan:
            c = (row[0] if row else round(out)) if scale == 'f' else v
            f = v if scale == 'f' else (row[0] if row else round(out))
            lines.append('In a fan oven, use about {:g}°C or {:g}°F.'.format(c - 20, f - 25))
    # A leftover "c" here meant Celsius, so it must not be read as cups later.
    return lines, re.sub(r'(?<!\d)(?<!\d )\bc\b', ' ', rest)


def lengths(s):
    """Pan sizes between inches and centimeters."""
    unit = (r'(inch(?:es)?|"|in(?= (?:in |to |pan|tin|round|square|cake|springform|pie|dish))'
            r'|cm|centimet(?:er|re)s?|mm|millimet(?:er|re)s?)')
    by = r'\s*(?:x|by)\s*'
    pattern = (r'(?<![\d./])(' + NUM + r')\s*' + unit + '?(?:' + by + '(' + NUM + r')\s*' + unit + '?)?(?:'
               + by + '(' + NUM + r')\s*' + unit + '?)?')
    lines, rest = [], s
    for m in re.finditer(pattern, s):
        sizes = [value(m.group(i)) for i in (1, 3, 5) if m.group(i)]
        given = m.group(6) or m.group(4) or m.group(2)
        if not given and len(sizes) == 1:
            continue
        rest = rest[:m.start()] + ' ' * (m.end() - m.start()) + rest[m.end():]
        if not given:
            given = 'cm' if 'inch' in rest or max(sizes) > 18 else 'inch'
        dims = ' x '.join('{:g}'.format(round(x, 2)) for x in sizes)
        inches = given[0] in 'i"'
        per = 1 / 2.54 if inches else 25.4 if given.startswith('m') else 2.54
        out = [x / per for x in sizes]
        shown = ' x '.join('{:g}'.format(round(x, 1)) for x in out)
        whole = ' x '.join(str(round(x)) for x in out)
        if inches:
            line = '{} inch{} is {} cm'.format(dims, '' if sizes == [1.0] else 'es', shown)
            if min(sizes) >= 4 and shown != whole:
                line += ', so a matching pan is ' + whole + ' cm'
        else:
            line = '{} {} is about {} inches'.format(dims, 'mm' if per > 3 else 'cm', shown)
            if min(out) >= 4 and shown != whole and all(abs(x - round(x)) < 0.3 for x in out):
                line += ', close to a standard ' + whole + ' inch pan'
        lines.append(line + '.')
    return lines, rest


def convert(base, kind, food, target, size):
    """Exact arithmetic; crossing volume and weight needs the food's cup weight."""
    if ('vol' if target in VOLUME else 'mass') != kind:
        if not food:
            return None
        density = GRAMS[food] / VOLUME['cup']
        base = base * density if kind == 'vol' else base / density
    return base / size[target]


def default_targets(kind, unit, food, base, thin, weigh, size):
    """What to convert to when the person did not say."""
    if unit == 'stick' or unit in ('egg', 'white', 'yolk'):
        return ['g', 'tbsp']
    if kind == 'vol' and food:
        if thin and not weigh and unit != 'ml':
            return ['ml', 'g']
        return ['g', 'stick'] if food == 'butter' else ['g', 'oz']
    if kind == 'mass' and not food:
        return ['g'] if unit in ('oz', 'lb') else ['oz', 'lb'] if base >= 454 else ['oz']
    if kind == 'vol' and unit not in ('ml', 'cl', 'dl', 'l'):
        return ['ml'] + {'cup': ['tbsp'], 'tbsp': ['tsp'], 'pinch': ['tsp'], 'dash': ['tsp']}.get(unit, [])
    ml = convert(base, kind, food, 'ml', size)
    return ['cup' if ml >= 59 else 'tbsp' if ml >= 14 else 'tsp']


def answer(parts, food, targets, ctx, weigh, unknown):
    size, factor, unit = ctx['size'], ctx['factor'], parts[0][1]
    if unit == 'stick' and food != 'margarine':
        food = 'butter'
    elif unit == 'packet':
        food = food if food == 'powdered gelatin' else 'dry yeast'
    elif unit in COUNTED:
        food = {'egg': 'egg', 'white': 'egg white', 'yolk': 'egg yolk'}[unit]
    thin = food in THIN
    if unit == 'oz' and len(parts) == 1 and (thin or not food) and any(t in VOLUME for t in targets):
        parts, unit = [(parts[0][0], 'floz')], 'floz'  # "8 oz of milk in cups"
    kind = 'vol' if unit in VOLUME else 'mass'
    base = sum(v * size[u] for v, u in parts) * factor
    phrase = ' + '.join(fmt(v, u)[0] for v, u in parts)
    if food and unit not in ('egg', 'white', 'yolk'):
        phrase += ' of ' + food
    if factor != 1.0:
        known = {0.5: 'Half of ', 2.0: 'Double ', 3.0: 'Triple '}
        phrase = known.get(factor, frac_text(factor)[0] + (' of ' if factor < 1 else ' times ')) + phrase
    targets = [('ml' if kind == 'vol' and (thin or not food) else 'g') if t == 'metric' else t for t in targets]
    targets = [t for t in targets if len(parts) > 1 or t != unit]
    if not targets and factor != 1.0:
        text, exact = fmt(base / size[unit], unit)
        if unit in ('cup', 'tbsp', 'tsp') and not ctx['metric_cup']:
            if '.' in text and breakdown(base):
                # "2 tablespoons + 2 teaspoons" can be measured; "0.17 cup" cannot.
                quarters = base / TSP * 4
                text, exact = breakdown(base), abs(quarters - round(quarters)) < 1e-6
            else:
                text += in_spoons(base, text)
        return phrase + (' is ' if exact else ' is about ') + text + '.'
    targets = targets or default_targets(kind, unit, food, base, thin, weigh, size)
    outs, all_exact, crossed = [], True, False
    for t in targets:
        if t == 'oz' and kind == 'vol' and (thin or not food) and not weigh:
            t = 'floz'
        v = convert(base, kind, food, t, size)
        if v is None:
            samples = ['{} of {}'.format(fmt(convert(base, kind, f, t, size), t)[0], n) for f, n in
                       (('all-purpose flour', 'flour'), ('granulated sugar', 'sugar'), ('butter', 'butter'))]
            start = 'I do not have a weight for {}. '.format(unknown) if unknown else 'That depends on the ingredient. '
            return start + '{} is about {}, {} or {}.'.format(phrase, *samples) + ('' if unknown else ' What are you measuring?')
        text, exact = fmt(v, t)
        cross = (t in VOLUME) != (kind == 'vol')
        crossed = crossed or cross
        # A stick of butter is half a cup by definition; other crossings, eggs and packets are typical weights.
        all_exact = (all_exact and exact and (not cross or 'stick' in (unit, t))
                     and t not in COUNTED and unit not in COUNTED)
        if t == 'cup' and not ctx['metric_cup'] and ('/8' in text or '.' in text):
            text += in_spoons(v * size['cup'], phrase)
        if t == 'tbsp' and '/3' in text and v > 1:
            text += ' ({} + {})'.format(fmt(int(v), 'tbsp')[0], fmt(round((v - int(v)) * 3), 'tsp')[0])
        if t == 'oz' and kind == 'vol':
            text += ' by weight'
        outs.append(text)
    line = phrase + (' is ' if all_exact else ' is about ') + ' or '.join(outs) + '.'
    if crossed and food == 'all-purpose flour':
        line += ' That is for flour spooned into the cup and leveled.'
    if crossed and food == 'kosher salt':
        line += ' That is for Diamond Crystal; Morton is nearly twice as heavy.'
    return line


def memory_file():
    home = os.environ.get('WISH_BAKING_UNIT_CONVERTER_HOME')
    folder = Path(home) if home else Path(__file__).resolve().parent.parent / '.brainstem_data' / 'baking_unit_converter'
    return folder / 'last.json'


def recall():
    try:
        return json.loads(memory_file().read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def remember(parts, food, targets):
    # Only the last amount is kept, so "what about sugar?" works. Failing to save is harmless.
    try:
        memory_file().parent.mkdir(parents=True, exist_ok=True)
        memory_file().write_text(json.dumps({'parts': parts, 'food': food, 'targets': targets}), encoding='utf-8')
    except OSError:
        pass


def amounts(s, ctx):
    """Answer every amount in the ask."""
    scoop = re.search(r'how many (' + NUM + r')\s*(' + U + r')[^0-9]*(' + NUM + r')\s*(' + U + ')', s)
    if scoop:
        units = ['floz' if unit_of(scoop.group(i)) == 'oz' else unit_of(scoop.group(i)) for i in (2, 4)]
        if all(u in VOLUME for u in units):
            small, big = value(scoop.group(1)), value(scoop.group(3))
            count = big * ctx['size'][units[1]] / (small * ctx['size'][units[0]])
            return ['It takes {} of the {} measure to make {}.'.format(
                frac_text(count)[0], fmt(small, units[0])[0], fmt(big, units[1])[0])]
    foods = [(m.start(), m.end(), FOOD_WORDS[m.group(1)]) for m in FOOD_RE.finditer(s)]
    items, rest = [], s
    for m in QTY.finditer(s):
        part = (value(m.group(1)), unit_of(m.group(2)))
        if part[0] <= 0:
            continue
        rest = rest[:m.start()] + ' ' * (m.end() - m.start()) + rest[m.end():]
        if items:
            last = items[-1]
            before = last['parts'][-1][1]
            joined = s[last['end']:m.start()].strip() in ('', 'and', 'plus', '+', '&')
            if (joined and (before in VOLUME) == (part[1] in VOLUME) and before not in COUNTED
                    and part[1] not in COUNTED and ctx['size'][before] > ctx['size'][part[1]]):
                last['parts'].append(part)  # "1 cup plus 2 tablespoons" is one amount
                last['end'] = m.end()
                continue
        items.append({'parts': [part], 'start': m.start(), 'end': m.end()})
    for a, b, _ in foods:
        rest = rest[:a] + ' ' * (b - a) + rest[b:]
    targets = []
    for m in BARE.finditer(rest):
        if unit_of(m.group(1)) not in targets:
            targets.append(unit_of(m.group(1)))
    if re.search(r'\bmetric\b', rest) and not targets:
        targets.append('metric')
    eggs = re.search(r'how many (egg whites?|egg yolks?|eggs?)\b', s)
    if eggs and items:
        targets = [unit_of(eggs.group(1))]
    weigh = bool(re.search(r'\bweigh|\bheavy\b', s))
    labels = [f[2] for f in foods]
    old = recall()
    follow = re.search(r'^(?:and|what about|how about|ok|now)\b', s)
    if not items:
        if old and (targets or foods or ctx['factor'] != 1.0) and (
                follow or re.search(r'\b(?:that|it|this|those)\b', s)):
            items = [{'parts': [tuple(p) for p in old['parts']], 'food': labels[0] if labels else old['food']}]
            targets = targets or ([] if ctx['factor'] != 1.0 else old['targets'])
        elif len(targets) >= 2:
            source = targets[-1] if 'how m' in s else targets[0]
            targets = [t for t in targets if t != source]
            items = [{'parts': [(1.0, source)], 'food': labels[0] if labels else None}]
        elif foods and targets and targets[0] in VOLUME:
            items, targets = [{'parts': [(1.0, targets[0])], 'food': labels[0]}], []
        elif foods and (targets or weigh):
            items = [{'parts': [(1.0, 'cup')], 'food': labels[0]}]
        else:
            return []
    elif len(foods) == len(items):
        for item, label in zip(items, labels):
            item['food'] = label
    else:
        for i, item in enumerate(items):
            stop = items[i + 1]['start'] if i + 1 < len(items) else len(s)
            near = [f[2] for f in foods if item['start'] <= f[0] < stop]
            item['food'] = near[0] if near else labels[0] if len(set(labels)) == 1 else None
        if follow and old and not foods and not targets and ctx['factor'] == 1.0:
            # "and 3 cups?" keeps the ingredient and unit from last time.
            targets = old['targets']
            for item in items:
                item['food'] = old['food']
    other = re.search(r'\bof ([a-z]+(?: [a-z]+)?)(?= (?:in|to|into|is|are|as|weigh)\b|\s*[?.,!]|\s*$)', rest)
    unknown = other.group(1) if other and other.group(1) not in ('it', 'that', 'them', 'this', 'something') else None
    lines = [answer(i['parts'], i['food'], targets, ctx, weigh, unknown) for i in items]
    remember(items[-1]['parts'], items[-1]['food'], targets)
    return lines


class BakingUnitConverter(BasicAgent):
    def __init__(self):
        self.name = "BakingUnitConverter"
        self.metadata = {
            "name": self.name,
            "description": ("Converts baking amounts: cups, tablespoons, teaspoons, sticks, grams, ounces, pounds and ml, "
                            "by ingredient; oven temperatures (Fahrenheit, Celsius, gas mark, fan); pan sizes in inches "
                            "and cm; and halves or doubles an amount. Use it for any baking or cooking measurement."),
            "parameters": {
                "type": "object",
                "properties": {"ask": {
                    "type": "string",
                    "description": "The person's own words, with every amount, unit and ingredient, "
                                   "such as: how many grams is 2 cups of flour"}},
                "required": ["ask"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, ask="", **kwargs):
        try:
            text, ctx = normalize(ask or '')
            if not text:
                return HELP
            lines, text = temperatures(text)
            more, text = lengths(text)
            lines += more
            # After a temperature or pan answer, only go on if a real amount is left.
            if not lines or QTY.search(text):
                lines += amounts(text, ctx)
            return ' '.join(lines) if lines else HELP
        except ZeroDivisionError:
            return 'That has a zero on the bottom of a fraction, so I could not work it out.'
        except Exception as error:
            return 'I could not work that one out ({}). Try something like: 2 cups of flour in grams.'.format(type(error).__name__)


if __name__ == "__main__":
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        os.environ['WISH_BAKING_UNIT_CONVERTER_HOME'] = folder
        pip = BakingUnitConverter()
        checks = [
            ('how many grams is 2 cups of flour', '240 grams'),
            ('what about sugar?', '400 grams'),
            ('and 3 cups?', '600 grams'),
            ('350 F to celsius', '177°C'),
            ('how many teaspoons in a tablespoon', '3 teaspoons'),
            ('how many tablespoons in 2/3 cup', '10 tablespoons + 2 teaspoons'),
            ('200g sugar in cups', '1 cup'),
            ('a stick of butter in grams', '113 grams'),
            ('one and a half cups of milk in ml', '355 ml'),
            ('what is half of 3/4 cup', '1/4 cup + 2 tablespoons'),
            ('how many ounces in a cup', '8 fluid ounces'),
            ('9 inch pan in cm', '23 cm'),
            ('tell me a joke', 'I convert baking measures'),
        ]
        for ask, expected in checks:
            reply = pip.perform(ask=ask)
            assert expected in reply, (ask, reply)
        print("BakingUnitConverter self-test: {} of {}".format(len(checks), len(checks)))
