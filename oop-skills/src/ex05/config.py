STEPS = 3

REPORT_TEMPLATE = (
    'Report:\n'
    'We made {n} observations by tossing a coin: {tails} were tails and {heads} were heads. '
    'The probabilities are {tail_pct:.2f}% and {head_pct:.2f}%, respectively. '
    'Our forecast is that the next {steps} observations will be: '
    '{pred_tails} {tail_word} and {pred_heads} {head_word}.'
)
