import json,subprocess,requests,time,os
tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
API="https://meks3s-ff.myshopify.com/admin/api/2025-07/graphql.json"
def gql(q,v=None):
    return requests.post(API,json={"query":q,"variables":v or {}},headers={"X-Shopify-Access-Token":tok}).json()
P="/Users/nadilperera/Taurra/Research/ad-assets-handoff/video_hf1113_trim9s.mp4"
size=os.path.getsize(P)
t=gql("mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}",{"i":[{"filename":"polish-scrub-reaction-hf.mp4","mimeType":"video/mp4","httpMethod":"POST","resource":"VIDEO","fileSize":str(size)}]})['data']['stagedUploadsCreate']
tg=t['stagedTargets'][0]
form={p['name']:p['value'] for p in tg['parameters']}
r=requests.post(tg['url'],data=form,files={'file':('polish-scrub-reaction-hf.mp4',open(P,'rb'),'video/mp4')})
print('staged POST:',r.status_code)
f=gql("""mutation($s:String!){fileCreate(files:[{originalSource:$s,contentType:VIDEO,filename:"polish-scrub-reaction-hf.mp4",alt:"Customer reacting while scrubbing with The Polish at the bathroom sink"}]){files{id fileStatus} userErrors{message}}}""",{"s":tg['resourceUrl']})
print(json.dumps(f))
fid = f['data']['fileCreate']['files'][0]['id']
print("FILE_ID:", fid)
for i in range(24):
    rr=requests.post(API,json={"query":'query($id:ID!){node(id:$id){... on Video{fileStatus sources{url mimeType}}}}',"variables":{"id":fid}},headers={"X-Shopify-Access-Token":tok}).json()
    n=rr['data']['node']
    print(n['fileStatus'], [s['url'] for s in n['sources']])
    if n['fileStatus']=='READY' and n['sources']:
        break
    time.sleep(8)
