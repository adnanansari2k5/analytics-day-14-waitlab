"""Standard library only. Gaps in minutes, cyclic one-hour service."""
from itertools import accumulate
from csv import writer
from math import isclose

def stats(gaps):
    if len(gaps)!=6 or min(gaps)<=0 or sum(gaps)!=60:
        raise ValueError("Expected six positive gaps totalling an hour")
    return sum(g*g for g in gaps)/120, sum(max(0,g-10) for g in gaps)/60

def check(gaps):
    # Independent one-second midpoint sweep to the next departure.
    departures=[60*t for t in accumulate(gaps)]
    waits=[next(t-i-.5 for t in departures if t>i+.5) for i in range(3600)]
    mean,tail=stats(gaps)
    assert isclose(sum(waits)/3600/60,mean)
    assert isclose(sum(t>600 for t in waits)/3600,tail)

if __name__=='__main__':
    cases=[[10-k,10+k]*3 for k in range(10)]
    with open('results.csv','w',newline='') as f:
        w=writer(f)
        w.writerow(['short_min','long_min','mean_wait_min','over_10_pct','rider_hours_per_1000'])
        for gaps in cases:
            check(gaps)
            m,t=stats(gaps)
            w.writerow([*gaps[:2],m,round(100*t,2),round(m*1000/60,2)])
    check([1,2,3,4,5,45])
    assert stats(cases[0])==(5,0)
    assert stats(cases[8])==(8.2,.4)
    print('11 schedules verified against 39,600 midpoint arrivals')
