"""zones.py — picks the time zones of the round: "main", where it is about nine in the morning now (so today's clock records lie in the past and no midnight comes during the run), and "night", where midnight comes within 10 to 70 minutes (two-day tests). python3 zones.py prints them as JSON."""
import datetime as dt, json, zoneinfo
N = ['Pacific/Pago_Pago', 'Pacific/Honolulu', 'America/Anchorage', 'America/Los_Angeles', 'America/Denver', 'America/Chicago', 'America/New_York', 'America/Halifax', 'America/Sao_Paulo', 'America/Noronha', 'Atlantic/Azores', 'Europe/London', 'Europe/Berlin', 'Europe/Athens', 'Europe/Moscow', 'Asia/Dubai', 'Asia/Karachi', 'Asia/Dhaka', 'Asia/Bangkok', 'Asia/Singapore', 'Asia/Tokyo', 'Australia/Brisbane', 'Pacific/Noumea', 'Pacific/Fiji', 'Pacific/Tongatapu', 'Pacific/Kiritimati']
def pick(now=None):
    now = now or dt.datetime.now(dt.timezone.utc); L = {z: now.astimezone(zoneinfo.ZoneInfo(z)) for z in N}; h = lambda t: t.hour + t.minute / 60
    m = min(N, key=lambda z: abs(h(L[z]) - 9.3) + (5 if h(L[z]) < 8.6 else 0)); n = min(N, key=lambda z: (lambda left: left if left >= 32 else 999 + left)((24 - h(L[z])) * 60))
    return {'main': m, 'night': n, 'nightday': L[n].date().isoformat(), 'wait': round((24 - h(L[n])) * 60)}
if __name__ == '__main__': print(json.dumps(pick()))
