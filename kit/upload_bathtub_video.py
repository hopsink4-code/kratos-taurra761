import json,subprocess,urllib.request,os,sys
tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
API="https://meks3s-ff.myshopify.com/admin/api/2025-07/graphql.json"
def gql(q,v=None):
    r=urllib.request.Request(API,json.dumps({"query":q,"variables":v or {}}).encode(),{"X-Shopify-Access-Token":tok,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r))
    if 'errors' in d: print('GQL ERR', json.dumps(d['errors'])[:300])
    return d
P="/Users/nadilperera/Taurra/Research/ad-assets-handoff/bathtub_scrubber_v3.mp4"
size=os.path.getsize(P)
inp=[{"filename":"bathtub_scrubber_v3.mp4","mimeType":"video/mp4","httpMethod":"PUT","resource":"VIDEO","fileSize":str(size)}]
t=gql("mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}",{"i":inp})['data']['stagedUploadsCreate']
if t['userErrors']: print('UE',t['userErrors']); sys.exit(1)
tg=t['stagedTargets'][0]
h={p['name']:p['value'] for p in tg['parameters']}
r=urllib.request.Request(tg['url'],open(P,'rb').read(),h,method='PUT')
try:
    resp=urllib.request.urlopen(r)
    print('put ok', resp.status)
except urllib.error.HTTPError as e:
    print('PUT FAILED', e.code, e.read().decode()[:400])
    sys.exit(1)
f=gql("mutation($f:[FileCreateInput!]!){fileCreate(files:[{originalSource:$s,contentType:\"VIDEO\",filename:\"bathtub_scrubber_v3.mp4\",alt:\"Customer using The Polish in a freestanding bathtub\"}]){files{id fileStatus ... on Video{url}} userErrors{message}}}",{"s":tg['resourceUrl']})
print(json.dumps(f['data']['fileCreate']))
