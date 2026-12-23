"""True Cost Math in 3D: a lion explains the numbers, a rabbit shopper reacts; the chart of the old look becomes the card above them."""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core

LION, RABBIT = 17, 4
START = ['Oh no. How bad is it?', 'I have a bad feeling.', 'Is this about my wallet?', 'Wait. Let me sit down.']
MID = ['That much? Really?', 'My wallet just fainted.', 'Hold on. Say that again.', 'Nobody told me that!', 'Ouch.', 'So where does it all go?', 'That is a lot of carrots.']
THINK = ['Hmm. Give me a second.', 'I will guess. Do not laugh.', 'Okay, I have my answer.']


def rounded(im):
    im = im.convert('RGBA'); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 46, fill=255); im.putalpha(m); return im


def bars(R, sc):
    """Table card: only the rows shown so far, text stays large with up to five rows (cards over ~585 px hide the rabbit's ears)"""
    rows, S = sc['rows'], 2; n = max(1, min(sc['n'], len(rows))); mx = max(b + e for _, b, e, _ in rows) or 1; p = min(170, 545 // len(rows)); bh = int(p * .34); tx = int(p * .33)
    im = Image.new('RGB', (980 * S, (40 + p * n) * S), R.BG); d = ImageDraw.Draw(im); X, full = 48, 884
    for i, (lab, b, e, right) in enumerate(rows[:n]):
        y = 26 + i * p + tx / 2 + 4; f2 = R.font(R.ANTON, int(min(56, p * .4)) * S); room = full * S - d.textlength(right, font=f2) - 40 * S; z = int(min(42, p * .3))
        while z > 22 and d.textlength(lab, font=R.font(R.MONT, z * S)) > room: z -= 1
        d.text((X * S, y * S), lab, font=R.font(R.MONT, z * S), fill=R.WHITE, anchor='lm'); d.text(((X + full) * S, y * S), right, font=f2, fill=R.WHITE, anchor='rm')
        t = 26 + i * p + int(p * .47); wb, we = full * b / mx, full * e / mx
        if we > 2: d.rounded_rectangle([(X + max(0, wb - 10)) * S, t * S, (X + wb + we) * S, (t + bh) * S], radius=10 * S, fill=R.ORANGE)
        if wb > 2: d.rounded_rectangle([X * S, t * S, (X + wb) * S, (t + bh) * S], radius=10 * S, fill=R.GREY)
    return rounded(im.resize((980, im.height // S), Image.LANCZOS))


def card(R, frame, v, i, base):
    if 'scenes' in v and v['scenes'][i]['t'] == 'bars': return bars(R, v['scenes'][i])
    f = (R.finish(frame(base, v, i, 99.0, 1.0)) if 'scenes' in v else R.finish(frame(base, v, i, 99.0, ''))).convert('RGB')
    if 'scenes' in v:
        T = v['scenes'][i]['t']; box = dict(tag=(0, 330, 1080, 960), meter=(0, 600, 1080, 1060), split=(0, 340, 1080, 960), tf=(0, 340, 1080, 1100)).get(T) or (0, 1000 - len(v['scenes'][i].get('rows') or v['scenes'][i].get('o') or [1, 2]) * 105 - 58, 1080, 1000 + len(v['scenes'][i].get('rows') or v['scenes'][i].get('o') or [1, 2]) * 105 - 28)
    else: box = (0, 190, 1080, 720) if i == 0 else (0, 190, 1080, 840) if i == 1 else (0, 840, 1080, 1370 if i == 2 else 1590)
    im = f.crop(box)
    if 'scenes' in v and T == 'tf': im = Image.new('RGB', (1080, 580)); im.paste(f.crop((0, 340, 1080, 700)), (0, 0)); im.paste(f.crop((0, 880, 1080, 1100)), (0, 360))   # no empty gap
    k = min(1.0, 585 / (im.height * 980 / 1080)); im = rounded(im.resize((int(980 * k), int(im.height * 980 / 1080 * k)), Image.LANCZOS))
    c = Image.new('RGBA', (980, im.height)); c.alpha_composite(im, ((980 - im.width) // 2, 0)); return c      # full width: the engine scales pictures by width


def render(R, RM, v, mp4, n=0):
    if not core.on(n): return None
    try:
        rnd = random.Random(v['title']); ep = core.Ep(Path(mp4).with_suffix(''), 'en', 'lofi'); base = R.background(); fr = RM.frame if 'scenes' in v else R.frame
        pl = rnd.choice(['dukkan', 'kafe', 'sehir', 'meydan']); react = {0: rnd.choice(START)}; B = v['beats']; mids = rnd.sample(MID, 2)
        for j, i in enumerate(sorted({len(B) // 2, len(B) - 2})): react.setdefault(i, mids[j % 2])
        for i, b in enumerate(B):
            pic = [ep.pic(card(R, fr, v, i, base))]
            if b in ('Pick one.', 'Think about it.', 'Guess first.'): ep.say(pl, LION, RABBIT, b, pic, i); ep.say(pl, RABBIT, LION, rnd.choice(THINK), pic, i); continue
            ep.say(pl, LION, RABBIT, b, pic, i)
            if i in react and i < len(B) - 1: ep.say(pl, RABBIT, LION, react[i], pic, i)
        return core.make(ep, mp4)
    except Exception as e:
        print(f'::warning::3D episode failed, old look: {type(e).__name__} {str(e)[:200]}', flush=True); return None
