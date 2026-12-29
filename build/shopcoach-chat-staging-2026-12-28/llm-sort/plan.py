U='https://shopview.atlassian.net/browse/'
L=lambda k:f'[{k}|{U}{k}]'
P=lambda s:'Shop Coach [LLM]: '+s
KEEP=dict(  # title changes, kept open
 **{'SV-15215':P('a list of faults ending in "Fix all of it" often plans an inspection or diagnoses instead of the repairs'),
 'SV-15193':P('some job names don\'t say what will be done ("Alternator", "Rear", "Paint it"), also on the estimate'),
 'SV-15198':P('text that isn\'t a job for today is planned and ticked (next visit, another shop, an office note, the kind of trailer)'),
 'SV-15218':P('the same work or part can be planned twice on two lines (front end rebuild and its pieces, a belt and a spare)')})
TAG=['SV-15149','SV-15150','SV-15159','SV-15190','SV-15195','SV-15216','SV-15232','SV-15262','SV-15269','SV-15276']
FUN={'SV-15226':'Shop Coach: ordinary numbers are hidden as "[amount removed]": "charge 4 batteries" in the job name, and the hours in a reply',
     'SV-15208':'Shop Coach: "swap the starter and test" or "checked the alternator, needs an alternator" leaves out the part, or plans only a test'}
OBS={
'SV-15151':(None,'Closing this one. It is only about how a chat reply reads after a split. The split itself works, and the wording of the reply does not reach the work order or the customer, so it does not need its own fix.'),
'SV-15201':(None,'Closing this one. It is a variation in how the LLM reads one short phrase. The same change of mind came out right on six other jobs, and naming the part ("we supply the radiator") also works. How ShopCoach reads who supplies a part is still covered by '+L('SV-15142')+'.'),
'SV-15200':('SV-15226','Closing this one in favour of '+L('SV-15226')+'. Both come from the same price-hiding rule (MoneyScrub.php), so one fix covers both. The hours example from here is now on that ticket.'),
'SV-15237':('SV-15208','Closing this one in favour of '+L('SV-15208')+'. In both, a message with a word like "checked" or "test" is treated as only a check, so the part is left off. The examples from here are now on that ticket.'),
'SV-15219':('SV-15215','Closing this one in favour of '+L('SV-15215')+'. Both are about how the LLM reads a list of faults that ends with "Fix all". One ticket is enough to follow it, and the examples from here are now there.'),
'SV-15249':('SV-15193','Closing this one in favour of '+L('SV-15193')+'. Both are job names written by the LLM that do not say what will be done. The examples from here are now on that ticket.'),
'SV-15231':('SV-15198','Closing this one in favour of '+L('SV-15198')+'. Both are about the LLM planning text that is not a job for today. The examples from here are now on that ticket.'),
'SV-15274':('SV-15198','Closing this one in favour of '+L('SV-15198')+'. Both are about the LLM planning text that is not a job for today. The examples from here are now on that ticket.'),
'SV-15268':('SV-15218','Closing this one in favour of '+L('SV-15218')+'. Both are about the LLM counting the same work or part on two lines. The examples from here are now on that ticket.'),
}
FUNOBS=['SV-15200','SV-15237']  # fixed code rules, no LLM tag
MOVE={
'SV-15226':'*Also covered here:* the same price-hiding rule removes the hours from a reply (from '+L('SV-15200')+').\n* "How long will the whole job take?" gets _"The two jobs [amount removed] estimated hours"_. The real total was 6.5 h (S2-76666).\n* To check the fix: the reply shows the hours, and real prices such as "$400" stay hidden.',
'SV-15208':'*Also covered here:* messages that say what was checked and then what is needed (from '+L('SV-15237')+').\n* "Checked the alternator output, needs an alternator" plans only "Check alternator", 0.75 h, with no alternator (S2-77885, S2-77906).\n* "Tested the starter draw, needs a starter" plans the starter job, but the starter is only under {{Optional parts}} (S2-77907).\n* To check the fix: the part that is needed is in {{Parts}}, with the hours to replace it.',
'SV-15215':'*Also covered here:* a list of faults without an inspection in front (from '+L('SV-15219')+').\n* "Mudflap torn off, horn dead, brake light out. Fix all" plans three diagnoses, with no repair and no parts (S2-77473). This kind of message went wrong 7 of 13 times.\n* Expected: one repair for each fault, with its parts.',
'SV-15193':'*Also covered here:* jobs added with a short second message (from '+L('SV-15249')+').\n* "Replace the front shocks", then "Same for the rear", gives a job named only "Rear" (S2-78141).\n* "Replace the fuel tank strap", then "Paint it", gives a job named only "Paint it" (S2-78134).\n* Expected: "Replace rear shocks" and "Paint fuel tank strap".',
'SV-15198':'*Also covered here:* other text that is not a job.\n* *Office notes* (from '+L('SV-15231')+'): "Replace the starter. Fix the email address on the account" also plans "Fix email address", 0.5 h, ticked (S2-77724).\n* *The kind of trailer* (from '+L('SV-15274')+'): "HD Electric brake trailer, brake inspection and bearing service" also plans "HD Electric brake trailer", 6 h and 4 seals, ticked (S2-81602).\n* Expected: only the work asked for today is planned.',
'SV-15218':'*Also covered here:* a spare part for the customer (from '+L('SV-15268')+').\n* "Replace the alternator belt and give him a spare belt" plans 3 belts instead of 2, all ticked (S2-81332). It went wrong 10 of 14 times.\n* Expected: the belt that is fitted and the spare are each there once.',
}
