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


def card(R, frame, v, i, base):
    f = (R.finish(frame(base, v, i, 99.0, 1.0)) if 'scenes' in v else R.finish(frame(base, v, i, 99.0, ''))).convert('RGB')
    if 'scenes' in v:
        T = v['scenes'][i]['t']; box = dict(tag=(0, 330, 1080, 960), meter=(0, 600, 1080, 1060), split=(0, 340, 1080, 960), tf=(0, 340, 1080, 1100)).get(T) or (0, 1000 - len(v['scenes'][i].get('rows') or v['scenes'][i].get('o') or [1, 2]) * 105 - 40, 1080, 1000 + len(v['scenes'][i].get('rows') or v['scenes'][i].get('o') or [1, 2]) * 105 - 10)
    else: box = (0, 190, 1080, 720) if i == 0 else (0, 190, 1080, 840) if i == 1 else (0, 840, 1080, 1370 if i == 2 else 1590)
    im = f.crop(box); k = min(1.0, 780 / (im.height * 980 / 1080)); im = rounded(im.resize((int(980 * k), int(im.height * 980 / 1080 * k)), Image.LANCZOS))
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
