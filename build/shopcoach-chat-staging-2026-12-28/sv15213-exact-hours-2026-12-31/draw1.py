import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/skills/shopcoach-llm-testing/tools'); from draw import *
G=(0,125,60)
a=shot('pic/good',[880,120,2520,1700],'Exact number: right','S2-86924 · 2014 Freightliner Cascadia · staging v26.52.5 · 31 December 2026',[('msg',1)],[('est',2,{'ink':False,'pad':6})],['1. Joe\'s message, typed in the chat.','2. Estimated is 1.0 h, the number that was asked for. It was 1.25 h.'],'pic/1-exact-number-right-hd.png','rv1',G)
b=shot('pic/bad',[880,300,2520,1700],'"Add 25%": still wrong','S2-86918 · 2014 Freightliner Cascadia · staging v26.52.5 · 31 December 2026',[('msg',1)],[('est',2,{'ink':False,'pad':6})],['1. The request.','2. Estimated went from 8.75 h to 13.75 h. 8.75 h plus 25% is 11 h.'],'pic/2-percentage-still-wrong-hd.png','rv2')
