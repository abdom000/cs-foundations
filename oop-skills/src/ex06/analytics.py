from random import randint
import logging
import json
import urllib.request
import urllib.parse

class Research:
    def __init__(self, path, log_path='analytics.log', token='', chat_id=''):
        self.path = path
        self.token = token
        self.chat_id = chat_id
        self.logger = logging.getLogger('analytics')
        self.logger.setLevel(logging.INFO)
        if not self.logger.handlers:
            fh = logging.FileHandler(log_path, encoding='utf-8')
            fmt = logging.Formatter('%(asctime)s %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
            fh.setFormatter(fmt)
            self.logger.addHandler(fh)

    def file_reader(self, has_header=True):
        self.logger.info(f'Reading file: {self.path}')
        rows = []
        with open(self.path, 'r', encoding='utf-8') as f:
            lines = f.read().splitlines()
        if not lines:
            raise ValueError('Empty file')
        start = 1 if has_header else 0
        if has_header:
            header = lines[0].strip()
            if header.replace(' ', '').lower() != 'head,tail':
                raise ValueError('Bad header')
        for line in lines[start:]:
            parts = line.split(',')
            if len(parts) != 2:
                raise ValueError('Bad row')
            a, b = parts[0].strip(), parts[1].strip()
            if a not in ('0', '1') or b not in ('0', '1') or a == b:
                raise ValueError('Bad values')
            rows.append([int(a), int(b)])
        self.logger.info(f'Loaded {len(rows)} rows')
        return rows

    def send_telegram(self, text):
        self.logger.info('Sending Telegram message')
        if not self.token or not self.chat_id:
            self.logger.info('Missing token/chat_id, skip send')
            return False
        url = f'https://api.telegram.org/bot{self.token}/sendMessage'
        data = json.dumps({'chat_id': self.chat_id, 'text': text}).encode('utf-8')
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                ok = resp.status == 200
                self.logger.info('Telegram sent' if ok else f'Telegram failed {resp.status}')
                return ok
        except Exception as e:
            self.logger.info(f'Telegram error: {e}')
            return False

class Calculations:
    def __init__(self, data, logger):
        self.data = data
        self.logger = logger

    def counts(self):
        self.logger.info('Calculating counts of heads and tails')
        heads = sum(r[0] for r in self.data)
        tails = sum(r[1] for r in self.data)
        return heads, tails

    def fractions(self, heads, tails):
        self.logger.info('Calculating fractions')
        n = heads + tails
        if n == 0:
            return 0.0, 0.0
        return heads * 100.0 / n, tails * 100.0 / n

    def predict_random(self, steps):
        self.logger.info(f'Predicting {steps} random observations')
        out = []
        for _ in range(steps):
            h = randint(0, 1)
            t = 1 - h
            out.append([h, t])
        return out

    def predict_last(self):
        return self.data[-1] if self.data else [0, 0]

class Analytics(Calculations):
    def save_file(self, data, filename, ext):
        path = f'{filename}.{ext}'
        self.logger.info(f'Saving to {path}')
        if isinstance(data, (list, tuple)):
            s = '\n'.join(str(x) for x in data)
        else:
            s = str(data)
        if not s.endswith('\n'):
            s = s + '\n'
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(s)
        self.logger.info('Saved successfully')
