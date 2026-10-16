import json,subprocess,urllib.request,os,time,sys
tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
API="https://meks3s-ff.myshopify.com/admin/api/2025-07/graphql.json"
def gql(q,v=None):
    r=urllib.request.Request(API,json.dumps({"query":q,"variables":v or {}}).encode(),{"X-Shopify-Access-Token":tok,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r));
    if 'errors' in d: print(d['errors'])
    return d
D="/Users/nadilperera/Taurra/Website/shrine-work/kit/gallery_infographics/"
names=[f"gi_slide{i}_{k}.png" for i in range(1,7) for k in("desktop","mobile")]
inp=[{"filename":n,"mimeType":"image/png","httpMethod":"PUT","resource":"IMAGE","fileSize":str(os.path.getsize(D+n))} for n in names]
t=gql("mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}",{"i":inp})['data']['stagedUploadsCreate']
res={}
for n,tg in zip(names,t['stagedTargets']):
    h={p['name']:p['value'] for p in tg['parameters']}
    r=urllib.request.Request(tg['url'],open(D+n,'rb').read(),h,method='PUT');urllib.request.urlopen(r)
    res[n]=tg['resourceUrl']
files=[{"originalSource":res[n],"contentType":"IMAGE","alt":"The Polish body scrubber infographic — "+n,"filename":n} for n in names]
f=gql("mutation($f:[FileCreateInput!]!){fileCreate(files:$f){files{id fileStatus} userErrors{message}}}",{"f":files})
print(json.dumps(f['data']['fileCreate']['userErrors']))
json.dump(res,open('/tmp/gi_build/staged.json','w'))
