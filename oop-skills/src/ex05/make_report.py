#!/usr/bin/env python3
from analytics import Research, Analytics
from config import STEPS, REPORT_TEMPLATE

def main():
    r = Research('data.csv')
    data = r.file_reader()
    a = Analytics(data)
    heads, tails = a.counts()
    head_frac, tail_frac = a.fractions(heads, tails)
    head_pct = head_frac * 100
    tail_pct = tail_frac * 100
    preds = a.predict_random(STEPS)
    pred_heads = sum(p[0] for p in preds)
    pred_tails = sum(p[1] for p in preds)
    tail_word = 'tail' if pred_tails == 1 else 'tails'
    head_word = 'head' if pred_heads == 1 else 'heads'
    text = REPORT_TEMPLATE.format(
        n=len(data),
        tails=tails,
        heads=heads,
        tail_pct=tail_pct,
        head_pct=head_pct,
        steps=STEPS,
        pred_tails=pred_tails,
        pred_heads=pred_heads,
        tail_word=tail_word,
        head_word=head_word
    )
    a.save_file(text, 'report', 'txt')

if __name__ == '__main__':
    main()
