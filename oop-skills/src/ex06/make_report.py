#!/usr/bin/env python3
from analytics import Research, Analytics
from config import LOG_PATH, STEPS, REPORT_TEMPLATE, TELEGRAM_TOKEN, TELEGRAM_CHAT_ID

def main():
    r = Research('data.csv', log_path=LOG_PATH, token=TELEGRAM_TOKEN, chat_id=TELEGRAM_CHAT_ID)
    try:
        data = r.file_reader(has_header=True)
        a = Analytics(data, r.logger)
        heads, tails = a.counts()
        head_pct, tail_pct = a.fractions(heads, tails)
        preds = a.predict_random(STEPS)
        pred_heads = sum(p[0] for p in preds)
        pred_tails = sum(p[1] for p in preds)
        head_word = 'head' if pred_heads == 1 else 'heads'
        tail_word = 'tail' if pred_tails == 1 else 'tails'
        txt = REPORT_TEMPLATE.format(
            n=heads + tails,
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
        a.save_file(txt, 'report', 'txt')
        r.logger.info('Report created')
        r.send_telegram('The report has been successfully created')
    except Exception:
        r.logger.info('Report failed')
        r.send_telegram("The report hasn't been created due to an error")

if __name__ == '__main__':
    main()
