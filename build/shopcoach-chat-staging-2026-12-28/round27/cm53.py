import re
exec(open('/tmp/coach/cm52.py').read().split("a='On a newer")[0])
a='On a truck from 2014, ShopCoach then adds 25% to the hours the advisor typed'
b=f'''*The most common case is a plain complaint with hours.* Wrong 6 of 6 times on a truck from 2014 (_added on 29 December 2026_):
* "AC not cooling, 2 hours" gives 2.5 h ({L('83019')}), the same in a list of two jobs ({L('83006')})
* "Heater not working, 2 hours" gives 2.5 h ({L('83020')})
* "Truck won't start, 2 hours diag" gives 2.5 h ({L('83021')})
* "Wipers don't work 1 hour" gives 1.25 h ({L('83022')})
* "Alternator not charging, 3 hours" gives 3.75 h ({L('83023')})

'''
up('SV-15197','85271',a,b+a)
