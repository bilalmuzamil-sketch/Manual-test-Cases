import sys; from kit import *
S=json.load(open('ids.json'))
def access(shop,key,co,on,f='Tia',l='TwoShops',e='two'): return SV(shop).api('POST','/api/contacts/change',{'id':S[key],'contact_id':S[key],'company_id':S[co],'first_name':f,'last_name':l,'email':f'bilal.muzamil+sv12577{e}@shopview.com','has_portal_access':on})[0]
if __name__=='__main__': print(access(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]=='on',*sys.argv[5:]))
