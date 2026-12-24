import json,sys
for d in json.load(open(sys.argv[1])):
    print('###',d['key'],d['action'],d['tms_id'],'|',d['title'],'|',d['automation'][12:90],'|',d['folder_path'].split('>')[-1])
    print('PRE',' · '.join(d['preconditions'])); print('ST',' '.join(f'{i+1}. {s}' for i,s in enumerate(d['steps'])))
    print('EX',' / '.join(f"{e['step']}: "+' + '.join(e['results']) for e in d['expected'])); print('SRC',str(d.get('source'))[:350]); print('NOTE',str(d.get('change_note'))[:350]); print()
