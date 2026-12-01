import re
P_WO="'Work orders → Create & Edit'"; P_PS="'Part sales → Create & Edit'"; P_CCE="'Customers → Create & Edit'"
P_AR="'View and Manage AP/AR Data'"; P_CV="'Customers → View'"; P_IV="'Invoicing & payments → View'"; P_FD="'See Financial Data'"; P_LOG="'View History Logs'"
ORDER=[P_CV,P_CCE,P_AR,P_WO,P_PS,P_IV,P_FD,P_LOG]
def join(xs):
    xs=list(xs)
    if len(xs)==1: return xs[0]
    return ', '.join(xs[:-1])+' and '+xs[-1]
def detect(steps_text, start_text='', title_exp=''):
    start_text=re.sub(r'\([^)]*\)','',start_text)
    t=(steps_text+' '+start_text).lower()
    te=title_exp.lower()
    p=set(); caps=[]
    t_wo=re.sub(r"(asset's |the )?work orders tab",'',t)
    if re.search(r'(open|reload|on|tick|find) (the )?work orders?\b|work order page|work order\'s (page|finance tab)|expand (the |its )?customer card|\w+\'s customer card|bill to field|"bill to" field|bill to value|change customer|authorizer|new work order|create work order|work orders list|board view|tech view|edit work order|change bill to|estimate send window|send(s)? the estimate',t_wo): p.add(P_WO)
    if re.search(r'create invoice',t) and 'part sale' not in t and 'invoices tab' not in t: p.add(P_WO)
    if re.search(r'(open|on|invoice|reload) (the )?part sale|part sale page|part sale\'s (page|finance tab)|new part sale',t): p.add(P_PS)
    if re.search(r'edit customer|edit icon|new customer|remove as default|bill invoices to|add contact|edit contact|new contact|delete the contact|credit terms?\b|ibs account number',t): p.add(P_CCE)
    if re.search(r'bill invoices to|remove as default|invoices tab|payments tab|deposits tab|deposit|payment|statement|aging|unapplied|credits? of|add a \$[\d.]+ credit|issue (a |an )?(\$[\d.]+ )?credit|credit terms?\b|open deposits|open payments',t): p.add(P_AR)
    if (P_CCE in p) and re.search(r'bill invoices to',te) and re.search(r'new customer|edit customer|edit icon',t): p.add(P_AR)
    if re.search(r"customer page|customers page|customer's page|\"'s page|page of \"|\bcustomers\b|pays for|invoices tab of|'s invoices tab|payments tab of|deposits tab of|credits of|assets tab|page of the contact|open deposits|open payments",t): p.add(P_CV)
    if re.search(r'finance tab|invoice|estimate|pdf|print|statement|go to invoice',t.replace('bill invoices to','')): p.update([P_IV,P_FD])
    if re.search(r'work order log|history log',t): p.add(P_LOG)
    if re.search(r'create invoice|invoice part sale|create the invoice|create an invoice',t): caps.append('create invoices')
    if re.search(r'add deposit|take a deposit|deposit link|new deposit|take the deposit',t): caps.append('take deposits')
    if re.search(r'new payment|take a payment|record a payment|submit (a|the) payment|payment window|pay the \$',t): caps.append('take payments')
    if re.search(r'delete the \$[\d.]+ payment|delete the payment',t): caps.append('delete payments')
    if re.search(r'\breverse\b',t): caps.append('reverse invoices')
    if re.search(r'issue (a |an )?(\$[\d.]+ )?credit|add a \$[\d.]+ credit|credit memo',t): caps.append('issue credits')
    if re.search(r'report|a/r aging|ar aging|open aging',t): caps.append('open reports')
    if re.search(r'email window|email icon|\bsend\b|"send"|send window',t): caps.append('send invoices and estimates')
    if re.search(r'click delete|delete customer|"delete"',t): caps.append('delete customers')
    if re.search(r"asset's page|asset page|asset \"|of asset|asset's work orders|work orders tab|assets tab|customer chip",t): caps.append('view assets and their work orders')
    if re.search(r'\bcsv\b|export the invoice list|as exported|export work order',t): caps.append('export invoices')
    if re.search(r'ibs batch',t): caps.append('open the IBS batch')
    if re.search(r'document design setting',steps_text.lower()): caps.append('NEEDS-SETTING')
    if 'delete customers' in caps: p.update([P_CCE,P_AR])
    return [x for x in ORDER if x in p], caps
def build(perms,caps,ctx=''):
    caps=[c for c in caps if c!='NEEDS-SETTING']
    if perms and caps: s='Sign in as a user whose role has '+join(perms)+' and can '+join(caps)+' (as today)'
    elif perms: s='Sign in as a user whose role has '+join(perms)
    elif caps: s='Sign in as a user whose role can '+join(caps)+' (as today)'
    else: s='Sign in as a user'
    if ctx and not ctx.startswith(','): ctx=','+ctx
    return s+ctx+'.'
