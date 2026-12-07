"""Simple discounted cost-benefit analysis for public policy scenarios."""
import csv
import argparse

def evaluate(rows, rate):
    if rate <= -1: raise ValueError('Discount rate must exceed -1')
    benefits = sum(b/(1+rate)**t for t,b,c in rows)
    costs = sum(c/(1+rate)**t for t,b,c in rows)
    return benefits-costs, benefits/costs if costs else None

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv_file')
    p.add_argument('--rates', nargs='+', type=float, default=[0.03,0.045,0.06])
    args = p.parse_args()
    with open(args.csv_file, newline='', encoding='utf-8') as f:
        rows = [(int(r['year']),float(r['benefit']),float(r['cost'])) for r in csv.DictReader(f)]
    for rate in args.rates:
        npv,bcr=evaluate(rows,rate)
        print(f'rate={rate:.1%}, NPV={npv:,.2f}, BCR={bcr:.3f}' if bcr is not None else f'rate={rate:.1%}, NPV={npv:,.2f}, BCR=undefined')
