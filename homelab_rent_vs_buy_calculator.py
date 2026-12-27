"""Homelab Rent vs Buy Calculator - break-even analysis over a horizon."""

def emi(principal, annual_rate, years):
    r=annual_rate/1200; n=years*12
    return principal*r*(1+r)**n/((1+r)**n-1) if r else principal/n

def compare(price=6000000, down_pct=20, loan_rate=8.5, loan_years=20,
            rent=18000, rent_hike=5.0, appreciation=6.0, horizon=15, maint_pct=0.5):
    down=price*down_pct/100; loan=price-down
    monthly=emi(loan,loan_rate,loan_years)
    balance, home_value, rent_total, buy_cash = loan, price, 0.0, down
    rows=[]
    for year in range(1,horizon+1):
        for _ in range(12):
            interest=balance*loan_rate/1200
            balance=max(0,balance-(monthly-interest))
        home_value*=1+appreciation/100
        rent_total+=rent*12; buy_cash+=monthly*12+price*maint_pct/100
        rent*=1+rent_hike/100
        equity=home_value-balance
        net_buy=buy_cash-equity  # cash spent minus equity owned
        rows.append((year,rent_total,net_buy,equity,balance))
    return monthly,down,rows

def main():
    monthly,down,rows=compare()
    print("=== Rent vs Buy Calculator ===")
    print("Home Rs 60,00,000 | Down payment Rs {:,.0f} | EMI Rs {:,.0f}/month".format(down,monthly))
    print("Starting rent Rs 18,000/month (+5%/yr), appreciation 6%/yr\n")
    print(f"{'Year':<6}{'Rent paid':>14}{'Net buy cost':>15}{'Equity':>14}{'Loan left':>14}")
    breakeven=None
    for year,rent_total,net_buy,equity,balance in rows:
        if year%3==0 or year==1:
            print(f"{year:<6}{rent_total:>14,.0f}{net_buy:>15,.0f}{equity:>14,.0f}{balance:>14,.0f}")
        if breakeven is None and net_buy<rent_total: breakeven=year
    print(f"\nBreak-even: buying becomes cheaper in year {breakeven}" if breakeven
          else "\nRenting stays cheaper across the whole horizon")
    print("\nSensitivity (net buy cost at year 15):")
    for appr in (3,6,9):
        _,_,r=compare(appreciation=appr)
        print(f"  Appreciation {appr}%/yr -> Rs {r[-1][2]:,.0f} vs rent paid Rs {r[-1][1]:,.0f}")

if __name__ == "__main__":
    main()
