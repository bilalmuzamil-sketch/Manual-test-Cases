# sheet_rows.py — header + rows holding a text from an exported csv/xlsx, as JSON. Usage: python3 sheet_rows.py <file> <text>
import sys,csv,json
f,t=sys.argv[1:3]
if f.lower().endswith('.csv'): L=[r for r in csv.reader(open(f,encoding='utf-8-sig',errors='replace'))]
else:
    import openpyxl; L=[[('' if c is None else str(c)) for c in r] for r in openpyxl.load_workbook(f,read_only=True).active.iter_rows(values_only=True)]
h=next((i for i,r in enumerate(L) if any(str(c).strip() in('Customer','Customer Name') for c in r)),0)
print(json.dumps({'head':[c.strip() for c in L[h]],'rows':[r for r in L[h+1:] if any(t in str(c) for c in r)][:5]}))
