import re
s=open('/tmp/coach/src/app/CoachEngine/LineBuilder/Application/Service/LineReviser.php').read(); f=s[s.index('private static function hoursByAmount'):]
am=re.search(r"\$amount = '(.*?)';",f)[1]; L=re.search(r"\$less = preg_match\('/(.*?)/i'",f)[1].replace("'.$amount.'",am); M=re.search(r"\$more = ! \$less && preg_match\('/(.*?)/i'",f)[1].replace("'.$amount.'",am)
for q in ['Take 30 minutes off the starter.','Take 45 min off.','15 minutes less','cut it by 30 minutes','Take half an hour off the starter.','Take 0.5 hours off.','add 30 minutes','add half an hour']:
    print(f'{q:38}','less' if re.search(L,q,re.I) else 'more' if re.search(M,q,re.I) else 'NOT READ')
