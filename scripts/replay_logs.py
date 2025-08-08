#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""日志回放脚本：汇总指定日期的信号质量情况"""
import argparse, os, json, glob

def iter_jsonl(path):
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            try:
                yield json.loads(line)
            except Exception:
                continue

def main():
    ap = argparse.ArgumentParser(description='回放 signal 日志并汇总')
    ap.add_argument('--date', required=True, help='YYYY-MM-DD')
    ap.add_argument('--market', default='US', help='US/HK/CRYPTO')
    ap.add_argument('--symbol', default=None, help='QQQ/AAPL/BTC-USDT 等')
    ap.add_argument('--base-dir', default=os.getenv('LOGS_BASE_DIR', 'data/logs'), help='日志根目录')
    args = ap.parse_args()

    y, m, d = args.date.split('-')
    day_dir = os.path.join(args.base_dir, 'signals', y, m, d, args.market.upper())
    if not os.path.exists(day_dir):
        print(f'没有找到日志目录：{day_dir}')
        return

    files = [os.path.join(day_dir, f'{args.symbol}.jsonl')] if args.symbol else glob.glob(os.path.join(day_dir, '*.jsonl'))
    total = passed = 0
    confs, rrs = [], []
    by_symbol = {}

    for fp in files:
        if not os.path.exists(fp): continue
        for obj in iter_jsonl(fp):
            total += 1
            sym = obj.get('symbol','?')
            by_symbol[sym] = by_symbol.get(sym, 0) + 1
            if obj.get('status') == 'passed':
                passed += 1
                confs.append(obj.get('confidence', 0.0))
                rrs.append(obj.get('rr', 0.0))

    rate = (passed/total*100.0) if total else 0.0
    print('=== 回放汇总 ===')
    print(f'日期: {args.date}  市场: {args.market.upper()}  文件数: {len(files)}  记录数: {total}  通过: {passed} ({rate:.2f}%)')
    if confs:
        print(f'平均置信度(通过): {sum(confs)/len(confs):.2f}  平均RR(通过): {(sum(rrs)/len(rrs)/len(rrs)) if rrs else 0:.2f}')
    if not args.symbol and by_symbol:
        print('Top 标的:')
        for k, v in sorted(by_symbol.items(), key=lambda kv: kv[1], reverse=True)[:10]:
            print(f'  {k}: {v}')

if __name__ == '__main__':
    main()
