'''Tip Splitter: works out a tip and who pays what, to the cent, from the person's own words.

Everything is computed in whole cents, so the shares always add up to the total.
'''

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/tip_splitter",
    "version": "1.0.0",
    "display_name": "Tip Splitter",
    "description": "Works out the tip on a bill and splits the total evenly or by what each person had, and shares pooled tips by hours.",
    "author": "Wish Well (RAR)",
    "tags": ["tip", "bill", "split", "restaurant", "money"],
    "category": "general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import os
import re
import time
from decimal import Decimal, ROUND_HALF_UP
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


OUT = ('I work out tips and split bills: tell me the bill, the tip and how many people, '
       'like "split $84 four ways with 20% tip".')
NEED_BILL = ('How much is the bill? Tell me that, and how many people are paying, and I will work it out. '
             'In US restaurants 15% to 20% is a common tip.')

# ---------- reading the words ----------

WORDS = {w: i for i, w in enumerate(
    'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen '
    'fifteen sixteen seventeen eighteen nineteen'.split())}
TENS = 'twenty thirty forty fifty sixty seventy eighty ninety'.split()
WORDS.update(zip(TENS, range(20, 100, 10)))
NW = '|'.join(WORDS)
RUN = re.compile(r'\b(?:a hundred|hundred|%s)\b(?:(?:(?<=hundred) and)? (?:hundred|thousand|%s)\b)*' % (NW, NW))

N = r'(\d+(?:\.\d+)?)'
B = r'(?<![\d.$])(\d{1,3})(?!\.?\d|\s*%)'  # a bare head count, never money or a percent
TAX = r'\b(?:sales )?(?:tax|vat|gst|hst)\b'
# The words that join "tax" to its amount: "tax came to another $6".
LINK = (r'(?:is|was|were|comes? to|came to|comes? out (?:to|at)|came out (?:to|at)|works? out (?:to|at)|'
        r'worked out (?:to|at)|adds?|added|totals|totall?ed)')
SOFT = r'(?:another|an extra|an additional|a total of|about|around|just|only|exactly)'
# What a tax or tip was charged on: "tax on the whole bill was $6.48", "the tip on the $60 tab was $12".
CHARGED_ON = (r'(?: on| for)(?: (?:the|our|my|a|whole|entire|total|full|bill|check|cheque|tab|receipt|meal|food|order|'
              r'everything|thing|lot|it|all|of|us|dinner|lunch|brunch|breakfast|drinks|table|group|party|\$?\d+(?:\.\d+)?))+')
NOUN = (r'(?:ways?|people|persons?|folks|guys|girls|women|men|ladies|friends|buddies|diners|guests|heads|pax|'
        r'adults|roommates|colleagues|coworkers|servers|bartenders|waiters|waitresses|baristas|employees|'
        r'staff|of us|of them)\b')
FRIEND = r'(?:friends|others|other people|buddies|roommates|colleagues|coworkers|mates|siblings|kids|cousins)\b'
# How people weigh up a tip: "is $15 a good tip on $80".
JUDGE = r'(?:good|decent|fair|okay|ok|fine|enough|bad|big|small|normal|low|high|cheap|stingy|generous|too|much|little)'
# "$12 on $60", "$12 tip on a $60 bill", "$12 enough for $60": the first amount is the tip.
ART = r'(?:a |an |the |my |our )?(?:(?:bill|total|check|cheque|tab) of )?'
TIP_ON = (r'(\$?)' + N + r' (?:(?:is|was|as|be|a|an|the|cash|tip|gratuity|' + JUDGE + r') )*'
          r'(?:(?:on|out of) (?=' + ART + r'\$?\d)|(?:tip|gratuity|' + JUDGE + r') (?:for|to) (?=' + ART + r'(?:\$\d|\d\d)))')
# Words that can sit in front of a number without being someone's name.
NOT_NAMES = set('''a an the and or but so then plus with for from of on at to in is was were are it its that this
these those there we our us bill bills total subtotal check cheque tab receipt tip tips tipping tipped gratuity tax
split splitting divide divided share shared sharing each every everyone everybody person people about around like
roughly exactly just only also had got ordered spent ate owe owes has have cost costs came comes paid pay paying meal
food drinks drink wine beer beers dessert appetizers appetizer apps dinner lunch brunch breakfast coffee restaurant
pizza taxi cab uber ride haircut delivery order much many what whats how when where who if can could should would do
does did worked hours hour by between among than nearest up down round service one all both rest another amount price
whole thing say make making equals s re ll ve d m t calculate leave leaving left give add adding want need please
splitter calculator worth be includes including after before which while percent using into he'd groceries rent
gave giving good decent fair ok okay fine enough too tipper vat gst hst added adds extra'''.split())


def _run(m):
    '''Turn a run of number words into digits; "eighty four fifty" is how people say 84.50.'''
    out, cur, last = [], 0, None
    for w in m.group(0).split():
        if w in ('a', 'and'):
            continue
        if w in ('hundred', 'thousand'):
            cur = (cur or 1) * (100 if w == 'hundred' else 1000)
            last = 'big'
            continue
        v = WORDS[w]
        if last is None or last == 'big' or (last >= 20 and last % 10 == 0 and 0 < v < 10):
            cur += v
        else:
            out.append(cur)
            cur = v
        last = v
    out.append(cur)
    if len(out) == 2 and 10 <= out[1] < 100:
        return str(out[0] * 100 + out[1]) if out[0] < 10 else '%d.%02d' % tuple(out)
    return ' '.join(map(str, out))


def _clean(ask):
    '''Lower-case text where money is $12.50 and percents are 20%, plus the currency sign to answer in.'''
    t = ' ' + str(ask).lower() + ' '
    t = t.replace('\u2019', "'").replace('\u2013', '-').replace('\u2014', ' , ')
    cur = '$'
    for sign, pat in (('\u00a3', r'\u00a3|\bpounds?\b|\bquid\b|\bgbp\b'),
                      ('\u20ac', r'\u20ac|\beuros?\b|\beur\b'), ('\u20b9', r'\u20b9|\brupees?\b')):
        if re.search(pat, t):
            cur = sign
            t = t.replace(sign, '$')
    t = re.sub(r'(\d),(\d{3})(?!\d)', r'\1\2', t)
    if cur == '\u20ac':
        t = re.sub(r'(\d),(\d\d)(?!\d)', r'\1.\2', t)
    t = re.sub(r'\b50 ?[/-] ?50\b|\bfifty[ -]fifty\b', ' in half ', t)
    t = re.sub(r'\b\d{1,2}:\d\d\b|\btable (?:number )?\d+', ' ', t)
    t = re.sub(r'(\d)\s*-\s*(\d+\s*(?:%|per))', r'\1 or \2', t)
    t = t.replace('&', ' and ').replace('+', ' plus ').replace('-', ' ').replace(';', ' , ')
    t = re.sub(r'\.(?!\d)', ' , ', t)
    t = re.sub(r'[:?!()="*]', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    # "split eighty four ways" means 80 by 4, not 84 ways.
    t = re.sub(r'\b(%s) (two|three|four|five|six|seven|eight|nine) (ways?)\b' % '|'.join(TENS), r'\1 , \2 \3', t)
    t = RUN.sub(_run, t)
    t = re.sub(r'(\d) point (\d)', r'\1.\2', t)
    t = re.sub(r'(\d) and a half\b', r'\1.5', t)
    t = re.sub(r'(\d)\s*(?:%|percent\b|per cent\b|pct\b)', r'\1% ', t)
    # Any percent still without a number is being asked for: "what % is that".
    t = re.sub(r'(?<!\d)%|\bper cent\b|\bpct\b|\bpercentage\b', ' percent ', t)
    t = re.sub(r'(?<![\d.$])' + N + r'\s*\$(?!\s*\d)', r'$\1 ', t)
    t = re.sub(r'\$?\s*\b' + N + r'\s*(?:dollars?|bucks?|usd|euros?|eur|pounds?|gbp|quid|rupees?)\b', r' $\1 ', t)
    t = re.sub(r'\$\s+', '$', re.sub(r'\s+', ' ', t))
    t = re.sub(r'\$(\d+)(?: and)? (\d{1,2}) cents?\b', lambda m: '$%s.%02d' % (m.group(1), int(m.group(2))), t)
    t = re.sub(r'\btaxes\b', 'tax', t)
    t = re.sub(r'\bpre ?tax\b', 'before tax', t)
    t = re.sub(r'\bpost ?tax\b', 'after tax', t)
    t = re.sub(r'\b(with|after|before|including|without) the tax\b', r'\1 tax', t)
    t = re.sub(r'\bwith tax (?:of|being|at) ', 'tax was ', t)
    t = re.sub(r'\s+', ' ', t)
    # "tax on the whole bill was $6.48" becomes "tax was $6.48 , on the whole bill", so the amount
    # stays with the word it belongs to and is never taken for the bill.
    t = re.sub(r'\b(tax|vat|gst|hst|tip|gratuity)(' + CHARGED_ON + r') ' + LINK + r'(?: ' + SOFT + r')* (\$?\d+(?:\.\d+)?%?)',
               r'\1 was \3 , \2', t)
    return re.sub(r'\s+', ' ', t), cur


def _grab(pat, t):
    '''Find a phrase and blank it out, so its number is not read a second time as something else.'''
    m = re.search(pat, t)
    if not m:
        return None, t
    return m, re.sub(r'\s+', ' ', t[:m.start()] + ' ~ ' + t[m.end():])


def _cents(x):
    return int((Decimal(str(x)) * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def _is_name(w):
    return w.split()[-1] not in NOT_NAMES


def _people(t):
    '''How many are paying: (count, unit, came from a list of names, text left over).'''
    m, u = _grab(B + r' adults?(?: and| plus| ,)+ ' + B + r' (?:kids?|children|teens?)\b', t)
    if m:
        return int(m.group(1)) + int(m.group(2)), 'person', False, u
    m, u = _grab(B + r' (couples|families|households)\b', t)
    if m:
        return int(m.group(1)), {'couples': 'couple', 'families': 'family'}.get(m.group(2), 'household'), False, u
    # "me and 3 friends" is four people.
    for pat in (r'\b(?:me|i|myself)(?: and| plus| with)+ (?:my |the )?' + B + r'(?: other)?(?: [a-z]+)?',
                r'\bwith (?:my )?' + B + ' ' + FRIEND,
                B + r' (?:other )?[a-z]+ (?:and|plus) (?:me|i|myself)\b(?! had| only| just| got| want| need)',
                B + r' (?:other [a-z]+|others)\b'):
        m, u = _grab(pat, t)
        if m:
            return int(m.group(1)) + 1, 'person', False, u
    for pat in (B + r' (?:total |hungry )?' + NOUN,
                r'\b(?:between|among|amongst|by|into|party of|group of|table of|there (?:are|were|is|was)|'
                r'there.s|we.re|we are|we were)(?: the| all| us)? ' + B):
        m, u = _grab(pat, t)
        if m:
            return int(m.group(1)), 'person', False, u
    if re.search(r'\bin half\b|down the middle|\bhalves\b|both of us|half each', t):
        return 2, 'person', False, t
    w = r'(?:my |the |our )?[a-z]+'
    sep = r'(?:\s*,\s*(?:and )?| and )'
    for pat in (r'\b(?:between|among|amongst) (%s(?:%s%s)+)' % (w, sep, w), r'\b((?:me|myself)(?:%s%s)+)' % (sep, w)):
        m = re.search(pat, t)
        if m:
            count = 0
            for name in re.split(sep, m.group(1)):
                if not _is_name(name):
                    break
                count += 1
            if count > 1:
                return count, 'person', True, t
    m = re.search(r'\b(%s) and (?:i|me|myself)\b' % w, t)
    if m and _is_name(m.group(1)):
        return 2, 'person', True, t
    if re.search(r'\bwith (?:my |a |1 )?(?:wife|husband|partner|friend|boyfriend|girlfriend|mom|mum|dad|date|'
                 r'roommate|brother|sister|buddy|coworker|boss)\b', t):
        return 2, 'person', True, t
    return None, 'person', False, t


DISH = r'food|meal|order|share|part|stuff|dinner|lunch|plate|half|entree|dish|burger|steak|salad|pasta|items|portion|total'
SUBJ = r'(?<!the )\b((?:my )?[a-z]+)(?:[^a-z\s]s)?'
VERB_ITEM = (SUBJ + r'(?: (?:side|drinks|' + DISH + r'))?(?: (?:only|just|also))?'
             r' (?:had|got|ordered|spent|ate|owes?|is|was|were|has|cost|drank)'
             r'(?:(?: (?!and |with )[a-z0-9]+){0,5}? \$' + N +
             r'|(?: (?!and |with )[a-z]+){0,5}? ' + N + r'(?!\d)(?!\.\d)(?! [a-z]+ (?:for|at) ))')


def _items(t):
    '''Amounts tied to a person: "I had $20 and Sam had $30", or "Sam 20, Jo 30".'''
    t = re.sub(r'\b(?:i|mine|my (?:' + DISH + r'))\b', 'me', t)
    found = []

    def keep(name, value, whole):
        if not _is_name(name):
            return whole
        found.append((name, _cents(value)))
        return ' ~ '

    t1 = re.sub(VERB_ITEM, lambda m: keep(m.group(1), m.group(2) or m.group(3), m.group(0)), t)
    sure = len(found)
    t2 = re.sub(r'\$' + N + r' for ((?:my )?[a-z]+)', lambda m: keep(m.group(2), m.group(1), m.group(0)), t1)
    t2 = re.sub(SUBJ + r' \$?' + N, lambda m: keep(m.group(1), m.group(2), m.group(0)), t2)
    if len(found) < 2:  # one loose "word number" is not evidence of a list of people
        found, t2 = found[:sure], t1
    merged = {}
    for name, c in found:
        merged[name] = merged.get(name, 0) + c
    return [[k, v] for k, v in merged.items()], t2


def _parse(t):
    s = dict(bill=None, tax=0, tax_pct=None, tax_in=False, disc=0, disc_pct=None, tip=None, tip_first=False,
             pct=[], guess=None, n=None, unit='person', items=[], included=False, step=0, mode='', whole=False)
    full = t
    wants_pct = bool(re.search(r'\bpercent\b', full))
    # Someone weighing up a tip they name means money, even without a dollar sign.
    s['asking'] = wants_pct or bool(re.search(r'\bis \$?' + N + r' (?:an? |the )?' + JUDGE + r'\b', full))
    if re.search(r'\bround(?:ed|ing)? (?:up|down|it|to|the|each|off|every|total)|(?:even|whole) dollar', t):
        m, t = _grab(r'\b(?:nearest|next|closest|multiple of) \$?(5|10|20)\b(?!\.\d)', t)
        s['step'] = int(m.group(1)) * 100 if m else 100
        s['mode'] = 'down' if ' down' in full else (
            'near' if re.search('nearest|closest', full) and ' up' not in full else 'up')
        s['whole'] = bool(re.search(r'round\w*(?: up| down| off)? (?:the )?total', full))

    # Percents: tax and discounts first, whatever is left is the tip.
    m, t = _grab(r'(?:\b(includ\w*|of which) )?(?:an? )?' + N + r'% (?:in )?' + TAX + r'(?! includ)', t)
    if m:
        s['tax_pct'], s['tax_in'] = m.group(2), bool(m.group(1))
    else:
        m, t = _grab(TAX + r'(?: (?:is|was|of|at|rate))* ' + N + r'%(?! (?:tip|gratuity))', t)
        if m:
            s['tax_pct'] = m.group(1)
    m, t = _grab(N + r'% (?:off|discount)\b', t)
    if m:
        s['disc_pct'] = m.group(1)
    num = r'\d+(?:\.\d+)?'
    m, u = _grab(r'\bbetween (%s)%%? and (%s)%%' % (num, num), t)
    if m:
        s['pct'], t = [m.group(1), m.group(2)], u
    m = re.search(r'(?<![\d.$])(%s(?:%%?\s*, %s)*)%%?\s*,? (?:or|to|vs|versus) (%s)%%' % (num, num, num), t)
    if m:
        early = re.findall(num, m.group(1))
        s['pct'] += [p for p in early if Decimal(p) <= 40] + [m.group(2)]
        t = t[:m.start()] + ' '.join(p for p in early if Decimal(p) > 40) + ' ~ ' + t[m.end():]
    s['pct'] += re.findall(N + '%', t)
    t = re.sub(r'\s+', ' ', re.sub(N + '%', ' ~ ', t))
    s['pct'] = list(dict.fromkeys(s['pct']))[:5]
    if re.search(r'\b(?:no|without|zero|0|skip the|not) (?:a |any )?(?:tip|gratuity)\b(?! includ| yet)', full):
        s['pct'] = ['0']

    s['n'], s['unit'], named, t = _people(t)

    # Tax and discount given as money.
    if s['tax_pct'] is None:
        m, t = _grab(r'(?<!with )(?<!after )(?<!before )(?<!without )(?<!including )' + TAX +
                     r'(?: (?:of|at|' + LINK + '|' + SOFT + r'))* \$?' + N, t)
        if m:
            s['tax'] = _cents(m.group(1))
        else:
            m, t = _grab(r'(?:\b(includ\w*|of which) )?(?:an? )?\$?' + N +
                         r' (?:(?:in|of|for) (?:the )?)?' + TAX + r'(?! includ)', t)
            if m:
                s['tax'], s['tax_in'] = _cents(m.group(2)), bool(m.group(1))
    m, t = _grab(r'\$?' + N + r' (?:off|discount|coupon|gift card)\b', t)
    if not m:
        m, t = _grab(r'\b(?:coupon|discount|gift card)(?: (?:for|of|is|was))* \$?' + N, t)
    if m:
        s['disc'] = _cents(m.group(1))

    already = re.search(r'\balready\b', full) and re.search(r'\b(?:tip|tipped|gratuity|service)\b', full)
    inside = re.search(r'(?:tip|gratuity|service charge)(?: is| was| has been|.s)? (?:included|added)|'
                       r'includ\w* (?:the |a )?(?:tip|gratuity|service)', full)
    if (already or (inside and not s['pct'])) and not s['asking'] and not re.search(r"\bnot\b|n't\b", full):
        s['included'] = True

    # A tip given as a number. A bare "tip 20" means 20%; "$20" means money.
    on_form = False
    if not s['pct'] and not s['included']:
        first = False
        m, u = _grab(TIP_ON, t)
        on_form = bool(m)
        if not m:
            m, u = _grab(r'\b(?:tip|tips|tipped|tipping|gratuity)(?: (?:of|is|was|at|them|her|him|about|around|exactly|'
                         r'just|only|should be|the [a-z]+))* (\$?)' + N, t)
        if not m:
            m, u = _grab(r'\b(?:leave|left|leaving|add|adding|give|gave|giving)(?: (?:a|an|them|her|him|the [a-z]+))? '
                         r'(\$?)' + N + r'(?! (?:bill|tab|check))', t)
        if not m:
            m, u = _grab(r'(\$?)' + N + r' (?:cash |flat |for (?:the |a )?|as (?:a |the )?|(?:(?:a|an|' + JUDGE + r') )+)?'
                         r'(?:tip|gratuity)\b(?:(?! on| for)|(?=.*\$\d))', t)
            first = bool(m)
        if m:
            t = u
            v = Decimal(m.group(2))
            if not m.group(1) and 5 <= v <= 40 and not s['asking']:
                s['pct'], s['guess'] = [m.group(2)], _cents(v)
            else:
                s['tip'], s['tip_first'] = _cents(v), first

    # "The bill was $60 and I paid $72": the difference is the tip.
    paid = None
    m, u = _grab(r'\b(?:paid|with (?:the )?tip (?:is|was|came to)) \$?' + N, t)
    if m and re.search(r'\d', u):
        paid, t = _cents(m.group(1)), u

    # "What percent is 12 of 60": two amounts in any other wording. Close together they are
    # the bill before and after the tip; far apart, the small one is the tip itself.
    if (wants_pct and paid is None and s['tip'] is None and not s['pct'] and not s['included']
            and not re.search(r'\bshould\b', full)):
        pairs = re.findall(r'(\$?)' + N, t)
        signed = [raw for sign, raw in pairs if sign]
        amounts = signed if len(signed) > 1 else [raw for _, raw in pairs]
        if len(amounts) == 2:
            lo, hi = sorted(amounts, key=Decimal)
            close = Decimal(lo) * 3 >= Decimal(hi) * 2
            s['tip'] = _cents(Decimal(hi) - Decimal(lo)) if close else _cents(lo)
            t = re.sub(r'\$?' + N, ' ~ ', t) + ' ~ $' + (lo if close else hi)

    items, t = _items(t)
    if named and len(items) > 1:
        s['n'] = None
    money = [(bool(m.group(1)), _cents(m.group(2)), m.group(2)) for m in re.finditer(r'(\$?)' + N, t)]
    explicit = [c for e, c, _ in money if e]
    labelled = re.search(r'\b(?:bill|total|check|cheque|tab|subtotal|came to|comes to)\b', full)
    shared = re.search(r'\bshar(?:ed|ing)\b', full)
    no_tax_yet = not s['tax'] and s['tax_pct'] is None
    bill = None
    if explicit:
        bill = max(explicit) if labelled or items else sum(explicit)  # "food $80, drinks $30" is added up
    elif money:
        bill = max(c for _, c, _ in money)
    claimed = sum(c for _, c in items)
    if len(items) == 1 and (bill is None or bill <= claimed):
        bill, items = claimed, []
    elif len(items) > 1:
        if bill and bill < claimed:
            if shared:
                bill += claimed
            elif (no_tax_yet and len(money) == 1 and (money[0][0] or '.' in money[0][2]) and bill * 4 <= claimed
                  and re.search(r'(?<!before )(?<!after )(?<!with )(?<!without )' + TAX, full)):
                # One small amount left over, and they spoke of tax: that is the tax, however it was worded.
                s['tax'], bill = bill, None
            elif labelled and explicit:
                s['short'] = (bill, claimed)
            else:
                bill = None
        bill = bill or claimed
    if bill:
        # They may give the food, the tax or tip, and the final total too; do not add those twice.
        seen = [c for _, c, _ in money] + ([claimed] if items else [])
        tax, tip = 0 if s['tax_in'] else s['tax'], s['tip'] or 0
        for extra in (tax + tip, tax, tip):
            if extra and bill - extra in seen:
                bill -= extra
                break
    # "The total with tax was $78.48" and everyone's food is known: the gap is the tax.
    if (len(items) > 1 and no_tax_yet and not s['tax'] and not shared and s['n'] in (None, len(items))
            and 0 < (bill - claimed) * 4 <= claimed
            and re.search(r'\b(?:with|after|includ\w*) tax\b|\btax includ', full)):
        s['tax'], bill = bill - claimed, claimed
    s['bill'], s['items'] = bill, items
    if bill is not None and not items:
        rest = [(c, raw) for e, c, raw in money if not e and '.' not in raw and 200 <= c <= 4000]
        if not explicit and bill in [c for c, _ in rest]:
            rest.remove(next(r for r in rest if r[0] == bill))
        for c, raw in rest:
            can_tip = not s['pct'] and s['tip'] is None and not s['included'] and 'tip' in full
            if s['n'] is None and c < 1000:
                s['n'] = c // 100
            elif can_tip and 1000 <= c <= 3000 and (s['n'] or len(rest) > 1):
                s['pct'] = [raw]
            elif s['n'] is None and c <= 3000:
                s['n'] = c // 100
    if paid and bill and paid > bill and s['tip'] is None and not s['pct']:
        s['tip'] = paid - bill
    if bill and s['tip'] and s['tip'] > bill:
        if s['tip'] * 2 <= bill * 3:
            s['tip'] -= bill  # "I left $72 on a $60 bill" names the whole amount paid
        elif not on_form:
            s['bill'], s['tip'] = s['tip'], bill
    s['after_tax'] = bool(re.search(r'\btip\w*(?: (?!before\b)[\w.%$]+){0,7} (?:after|with|including) tax\b|'
                                    r'tip on (?:the )?tax', full))
    return s


# ---------- the sums ----------

def _allocate(total, weights):
    '''Share whole cents by weight; spare cents go to the largest fractions so nothing is lost.'''
    whole = sum(weights)
    raw = [Fraction(total) * w / whole for w in weights]
    out = [int(r) for r in raw]
    order = sorted(range(len(raw)), key=lambda i: out[i] - raw[i])
    for i in order[:total - sum(out)]:
        out[i] += 1
    return out


def _round(c, step, mode):
    q = Fraction(c) / step
    k = int(q)
    if mode == 'up' and q != k or mode == 'near' and q - k >= Fraction(1, 2):
        k += 1
    return k * step


def _pct_of(c, p):
    return int((Decimal(c) * Decimal(p) / 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def _trim(x):
    text = '%.1f' % float(x)
    if Decimal(str(x)) != Decimal(text) and isinstance(x, str):
        text = x
    return text[:-2] if text.endswith('.0') else text


def _money(c, cur):
    return '%s%s.%02d' % (cur, format(c // 100, ','), c % 100)


def _each(total, n, unit, cur):
    q, r = divmod(total, n)
    text = _money(q, cur) + (' each' if unit == 'person' else ' per ' + unit)
    if r:
        many = {'person': 'people', 'family': 'families'}.get(unit, unit + 's')
        text += ', with %d %s paying a cent more' % (r, unit if r == 1 else many)
    return text


def _label(name):
    if name in ('me', 'myself'):
        return 'You'
    return 'Your ' + name[3:] if name.startswith('my ') else name.capitalize()


def _pool(cents, t, n, cur):
    '''Share a pot of tips between staff, by hours when hours are given.'''
    if re.search(r'\b(?:hours?|hrs?)\b', t):
        jobs = []
        for m in re.finditer(r'(?:\b([a-z]+)(?: (?:worked|did|had|for|was|got|put in|has|is|with|at))* )?(?<![\d.$])' + N, t):
            name = m.group(1)
            who = _label('me' if name == 'i' else name) if name and _is_name(name) else ''
            jobs.append((who, Fraction(m.group(2))))
        jobs = [j for j in jobs if j[1] > 0]
        if len(jobs) > 1 and n in (None, len(jobs)):
            hours = sum(h for _, h in jobs)
            parts = _allocate(cents, [h for _, h in jobs])
            lines = ['%s%s hours: %s' % (w + ', ' if w else '', _trim(float(h)), _money(c, cur))
                     for (w, h), c in zip(jobs, parts)]
            return 'Sharing %s in tips over %s hours, about %s an hour. %s.' % (
                _money(cents, cur), _trim(float(hours)), _money(int(cents / hours + Fraction(1, 2)), cur), '; '.join(lines))
        if jobs:
            return 'To share %s by hours, tell me each person and their hours, like "Ann 5 hours, Bob 8 hours".' % _money(cents, cur)
    if not n:
        return 'How many people are sharing the %s in tips? If it goes by hours, tell me each person and their hours.' % _money(cents, cur)
    q, r = divmod(cents, n)
    extra = ', with %d cent%s left over' % (r, '' if r == 1 else 's') if r else ''
    return '%s in tips shared by %d is %s each%s.' % (_money(cents, cur), n, _money(q, cur), extra)


def _report(s, cur, t, usual):
    base, tax, n = s['bill'], s['tax'], s['n'] or 1
    if s['tax_pct'] is not None:
        if s['tax_in']:
            base = int(Fraction(s['bill']) / (1 + Fraction(s['tax_pct']) / 100) + Fraction(1, 2))
            tax = s['bill'] - base
        else:
            tax = _pct_of(base, s['tax_pct'])
    elif s['tax_in']:
        base -= tax
    disc = _pct_of(base, s['disc_pct']) if s['disc_pct'] else s['disc']
    due = base + tax - disc
    if base <= 0 or due < 0:
        return 'Those amounts do not leave a bill to split. Tell me the bill again, with any tax or discount.'
    tip_base = base + tax if s.get('after_tax') else base

    names, weights, rest_n, note = [], [], 0, ''
    if s['items']:
        names = [_label(k) for k, _ in s['items']]
        weights = [Fraction(c) for _, c in s['items']]
        spare = s['bill'] - sum(c for _, c in s['items'])
        others = s['n'] - len(names) if s['n'] else (1 if len(names) == 1 else 0)
        if spare > 0 and others > 0:
            names.append('Everyone else' if not s['n'] else 'The other %s' % (others if others > 1 else 'person'))
            weights.append(Fraction(spare))
            rest_n = others
        elif spare > 0:
            weights = [w + Fraction(spare, len(weights)) for w in weights]
            note = ' The %s nobody claimed is shared evenly.' % _money(spare, cur)

    def settle(tip):
        total = due + tip
        shares = _allocate(total, weights) if weights else None
        if s['step'] and not s['included']:
            if shares:
                new = [_round(c, s['step'] * (rest_n or 1) if i == len(shares) - 1 and rest_n else s['step'], s['mode'])
                       for i, c in enumerate(shares)]
                if sum(new) >= due:
                    shares, total = new, sum(new)
            else:
                k = 1 if s['whole'] else n
                new = _round(Fraction(total, k), s['step'], s['mode']) * k
                total = new if new >= due else total
        return total - due, total, shares

    intro = _money(base, cur)
    if tax:
        intro += ' plus %s tax' % _money(tax, cur)
    if disc:
        intro += ' minus %s off' % _money(disc, cur)

    def who_pays(total, shares):
        if shares:
            bits = []
            for i, (name, c) in enumerate(zip(names, shares)):
                if rest_n > 1 and i == len(names) - 1:
                    bits.append('%s: %s' % (name, _each(c, rest_n, 'person', cur)))
                else:
                    bits.append('%s: %s' % (name, _money(c, cur)))
            return ' ' + '; '.join(bits) + '.' + note
        return ' Split %d ways, that is %s.' % (n, _each(total, n, s['unit'], cur)) if n > 1 else ''

    if s['included']:
        text = 'The tip is already in the %s, so there is nothing to add.' % _money(due, cur)
        return text + who_pays(due, _allocate(due, weights) if weights else None)
    pcts, mine = s['pct'], False
    if not pcts and s['tip'] is None and usual:
        pcts, mine = [usual], True

    if s['tip'] is not None or len(pcts) == 1:
        asked = s['tip'] if s['tip'] is not None else _pct_of(tip_base, pcts[0])
        tip, total, shares = settle(asked)
        if tip == 0:
            text = 'With no tip, the total is %s.' % _money(total, cur)
        elif s['tip'] is not None or tip != asked:
            text = 'On %s, a %s tip is %s%% and the total is %s%s.' % (
                intro, _money(tip, cur), _trim(round(tip * 100 / tip_base, 1)), _money(total, cur),
                ' after rounding' if tip != asked else '')
            if s['tip'] is not None and re.search(r'\b(?:good|decent|fair|enough|okay|ok|cheap|stingy|generous|too (?:much|little|low|high))\b', t):
                text += ' In US restaurants 15% to 20% is common.'
        else:
            p = _trim(pcts[0])
            lead = 'your usual' if mine else ('an' if re.match(r'8|11(?!\d)|18(?!\d)', p) else 'a')
            text = 'On %s, %s %s%% tip is %s, so the total is %s.' % (intro, lead, p, _money(tip, cur), _money(total, cur))
        text += who_pays(total, shares)
        if n > 1 and tip and not shares and re.search(
                r'split (?:the |a )?tip\b|tip (?:per person|each|apiece)|each (?:person |of us )?(?:should )?tip', t):
            text += ' The tip alone is %s.' % _each(tip, n, s['unit'], cur)
        if (tax or disc) and tip and s['tip'] is None and not s.get('after_tax'):
            text += ' The tip is worked out before %s.' % (' and '.join(x for x in ('tax' if tax else '', 'the discount' if disc else '') if x))
        return text

    # No tip chosen: show the common ones rather than pick for them.
    lines = []
    if not pcts and not re.search(r'\btip|gratuity|\bpercent\b|\bwait(?:er|ress)', t):
        lines.append('With no tip, %s is %s.%s' % (intro, _money(due, cur), who_pays(due, _allocate(due, weights) if weights else None)))
    else:
        lines.append('On %s%s:' % (intro, ', split %d ways' % n if n > 1 and not weights else ''))
    for p in pcts or ['15', '18', '20']:
        tip, total, shares = settle(_pct_of(tip_base, p))
        line = '%s%% tip is %s, total %s' % (_trim(p), _money(tip, cur), _money(total, cur))
        if shares:
            line += '.' + who_pays(total, shares)
        else:
            line += ', ' + _each(total, n, s['unit'], cur) + '.' if n > 1 else '.'
        lines.append(line)
    return '\n'.join(lines)


# ---------- memory: the last bill, for "what if 5 people?", and a usual tip ----------

def _file():
    home = os.environ.get('WISH_TIP_SPLITTER_HOME')
    folder = Path(home) if home else Path(__file__).resolve().parent.parent / '.brainstem_data' / 'tip_splitter'
    return folder / 'memory.json'


def _load():
    try:
        data = json.loads(_file().read_text(encoding='utf-8'))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _save(data):
    try:
        _file().parent.mkdir(parents=True, exist_ok=True)
        _file().write_text(json.dumps(data), encoding='utf-8')
        return True
    except OSError:
        return False  # the answer still stands without memory


# People often never say "tip" or "bill": "I left $12 on $60, what percent is that?"
RELEVANT = re.compile(r'\btip|gratuity|\bsplit|\bdivid|\bbill\b|\btab\b|(?:the|our|my|a) (?:check|cheque)\b|\beach\b|\bways?\b|'
                      r'%|\bshare|\bpeople\b|\bowes?\b|\bof us\b|\bround|\bdinner|\blunch|\bbrunch|\brestaurant|in half|friends|'
                      r'\bpercent\b(?=.*\d)|\d.*\bpercent\b|\b(?:left|leave|leaving) (?:a )?\$\d|\bwait(?:er|ress)')


def _answer(ask):
    t, cur = _clean(ask)
    if not RELEVANT.search(t):
        return OUT
    mem = _load()
    if re.search(r'\b(?:forget|clear|remove)\b.*\b(?:usual|default|normal)\b', t):
        mem.pop('usual', None)
        return 'Done, I no longer have a usual tip for you.' if _save(mem) else 'I could not save that change.'

    # Staff sharing a pot of tips is a different sum from diners sharing a bill.
    pot = re.search(r'\$?' + N + r' (?:in |of |worth of |from )?(?:cash |total |the )?tips\b', t)
    staff = re.search(r'\b(?:servers|bartenders|waiters|waitresses|baristas|staff|employees|crew)\b|\btips? (?:pool|jar)\b|'
                      r'\bpool\w* (?:the |our )?tips|\btips\b.*\b(?:hours?|hrs?)\b|\b(?:hours?|hrs?)\b.*\btips\b', t)
    if ((pot or staff) and re.search(r'\btips?\b', t) and '%' not in t
            and not re.search(r'\bbill\b|\btab\b|\bpercent\b', t)):
        n, _, _, u = _people(t)
        m, v = _grab(r'\$' + N, u)
        if not m and pot:
            m, v = _grab(r'(?<![\d.$])' + N + r'(?= (?:in |of |worth of |from )?(?:cash |total |the )?tips\b)', u)
        if not m and re.search(r'\d', u):
            big = max(re.findall(N, u), key=Decimal)
            m, v = _grab(r'(?<![\d.$])(' + re.escape(big) + r')(?![\d.])', u)
        if m:
            return _pool(_cents(m.group(1)), v, n, cur)
        return 'How much is in tips, and how many people are sharing it?'

    s = _parse(t)
    if s.get('short'):
        return 'Those do not add up: the bill is %s but the separate amounts come to %s. Which one is off?' % (
            _money(s['short'][0], cur), _money(s['short'][1], cur))
    if s['n'] == 0:
        return 'I need at least one person to split it between. How many are paying?'

    saved = ''
    if len(s['pct']) == 1 and re.search(r'\b(?:always|usual|usually|normally|default)\b', t):
        mem['usual'] = s['pct'][0]
        if not _save(mem):
            saved = 'I could not save your usual tip. '
        else:
            saved = 'I will use %s%% as your usual tip. ' % _trim(s['pct'][0])
        if s['bill'] is None:
            return saved.strip()

    last = mem.get('last')
    if not last or not 0 <= time.time() - last.get('when', 0) < 6 * 3600:
        last = None
    prefix = ''
    if s['bill'] is None:
        if s['tip'] is not None and s['tip_first'] and s['n']:
            return _pool(s['tip'], '', s['n'], cur)  # "split a $40 tip between 2"
        if s['tip'] is not None and s['asking'] and not last:
            return 'How much was the bill? Then I can tell you what percent %s is.' % _money(s['tip'], cur)
        if s['tip'] is not None and not s['asking'] and (not last or s['tip'] * 2 > last['bill']):
            s['bill'], s['tip'] = s['tip'], None  # "tip $45" with no other amount names the bill
        elif s['guess'] and not last:
            s['bill'], s['pct'] = s['guess'], []
        elif last and (s['n'] or s['pct'] or s['tip'] is not None or s['step']):
            for k in ('bill', 'tax', 'tax_pct', 'tax_in', 'disc', 'disc_pct'):
                s[k] = last[k]
            if not s['n']:
                s['n'], s['unit'], s['items'] = last['n'], last['unit'], last['items']
            if not s['pct'] and s['tip'] is None:
                s['pct'], s['tip'], s['included'] = last['pct'], last['tip'], last['included']
            cur, prefix = last['cur'], 'Using your last bill. '
        else:
            return NEED_BILL
    if s['bill'] <= 0:
        return 'That bill comes to nothing, so there is nothing to tip or split. How much is it?'
    text = _report(s, cur, t, mem.get('usual'))
    mem['last'] = dict(s, cur=cur, when=time.time())
    _save(mem)
    return saved + prefix + text


class TipSplitter(BasicAgent):
    def __init__(self):
        self.name = 'TipSplitter'
        self.metadata = {
            'name': self.name,
            'description': ('Works out a tip and splits a bill: evenly, or by what each person ordered with tax and tip shared '
                            'in proportion, with rounding or a tip already included. Says what percent a tip was. Also shares '
                            'pooled tips between staff by hours. Follow-ups such as "what if it is 5 people" reuse the last bill.'),
            'parameters': {
                'type': 'object',
                'properties': {'ask': {'type': 'string',
                                       'description': "The person's own words, with every amount, percent and head count they gave."}},
                'required': ['ask'],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, ask='', **kwargs):
        try:
            if not str(ask or '').strip():
                return NEED_BILL
            return _answer(str(ask)[:1000])
        except Exception as err:  # Pip must always have something to say
            return 'I could not work that one out (%s). Try it like "split $84 four ways with 20%% tip".' % type(err).__name__


if __name__ == '__main__':
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        os.environ['WISH_TIP_SPLITTER_HOME'] = tmp
        pip = TipSplitter()
        checks = [
            ('split $84.50 4 ways with 20% tip', ['$16.90', '$101.40', '$25.35 each']),
            ("what's the tip on $60?", ['$9.00', '$10.80', '$12.00']),
            ('me and 3 friends had a $100 dinner, tip 18%', ['$118.00', '$29.50 each']),
            ('I had $30 and Sam had $50, 20% tip', ['You: $36.00', 'Sam: $60.00']),
            ("Three of us ate out. My food was $18, Sam's was $24 and Jo's was $30. Tax on the whole bill was $6.48, "
             'and we want to tip 20% on the food before tax. If we share the tax and tip in proportion to what we '
             'ordered, what does each of us owe?', ['You: $23.22', 'Sam: $30.96', 'Jo: $38.70', '$92.88']),
            ("My meal was $20 and Kim's was $30. Tax came to $4 and we left a $10 tip on the whole thing. Who pays what?",
             ['You: $25.60', 'Kim: $38.40', '$64.00']),
            ("Mine was $18, Sam's $24, Jo's $30, and the total with tax was $78.48. Tip 20% before tax.",
             ['You: $23.22', 'Sam: $30.96', 'Jo: $38.70']),
            ('food was $72, tax was $6.48, total was $78.48, split 3 ways with 20% tip', ['$92.88', '$30.96 each']),
            ('the tip on the $60 bill was $12, what percent is that', ['$12.00 tip is 20%', '$72.00']),
            ('I left $12 on $60, what percent is that?', ['20%', '$72.00']),
            ('what percent tip is $9 on a $45 bill', ['20%', '$54.00']),
            ('the bill was $60 and I paid $72, what percent did I tip?', ['$12.00 tip is 20%', '$72.00']),
            ('left 9 bucks on a 45 dollar tab, what percentage is that', ['20%', '$54.00']),
            ('what % is 12 of 60?', ['20%', '$72.00']),
            ('is $15 a good tip on $75?', ['$15.00 tip is 20%', '$90.00']),
            ('split $100 3 ways no tip', ['$33.33 each', '1 person paying a cent more']),
            ('what if we do 5 ways with 25% tip', ['$125.00', '$25.00 each']),
            ('split $200 in tips between Ann 5 hours and Bob 3 hours', ['$125.00', '$75.00']),
            ('set a timer for 10 minutes', ['tips']),
        ]
        for said, wanted in checks:
            got = pip.perform(ask=said)
            for piece in wanted:
                assert piece in got, (said, piece, got)
        print('TipSplitter self-test: %d of %d' % (len(checks), len(checks)))
