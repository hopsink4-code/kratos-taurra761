import json,subprocess,urllib.request,os,time
tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
API="https://meks3s-ff.myshopify.com/admin/api/2025-07/graphql.json"
def gql(q,v=None):
    r=urllib.request.Request(API,json.dumps({"query":q,"variables":v or {}}).encode(),{"X-Shopify-Access-Token":tok,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r))
    if 'errors' in d: print(d['errors'])
    return d['data']
D="/Users/nadilperera/Taurra/Website/shrine-work/kit/gallery_infographics/hf_square/"
P="gid://shopify/Product/15189587984754"
names=[f"hf_s{i}.png" for i in range(1,7)]
t=gql("mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}",{"i":[{"filename":n,"mimeType":"image/png","httpMethod":"PUT","resource":"IMAGE","fileSize":str(os.path.getsize(D+n))} for n in names]})['stagedUploadsCreate']
res=[]
for n,tg in zip(names,t['stagedTargets']):
    h={p['name']:p['value'] for p in tg['parameters']}
    urllib.request.urlopen(urllib.request.Request(tg['url'],open(D+n,'rb').read(),h,method='PUT'));res.append(tg['resourceUrl'])
alts=["Gentle on skin, tough on grime — The Polish body scrubber with chevron ridges and soapy-hand grip","One scrubber, none of the usual problems — no mold hideouts, no monthly replacement, no scratchy texture","Turn your shower into a reset — exfoliate, stimulate, rinse in seconds","Built to last, not to be replaced — hangs to dry, dishwasher-safe","Made of one thing — one-piece silicone, nothing gets in","Works with any wash — body wash, bar soap, scrubs"]
d=gql("mutation($p:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$p,media:$m){media{id} mediaUserErrors{message}}}",{"p":P,"m":[{"originalSource":u,"mediaContentType":"IMAGE","alt":a} for u,a in zip(res,alts)]})['productCreateMedia']
print(d)
new=[m['id'] for m in d['media']]
time.sleep(20)
old=[n for n in gql('{product(id:"%s"){media(first:30){nodes{id alt ... on MediaImage{image{url}}}}}}'%P)['product']['media']['nodes']]
oldids=[n['id'] for n in old if n['id'] not in new and 'gi_slide' in n['image']['url']]
print('old',oldids)
# detach old from product, keep files
print(gql("mutation($f:[FileUpdateInput!]!){fileUpdate(files:$f){files{id} userErrors{message}}}",{"f":[{"id":i,"referencesToRemove":[P]} for i in oldids]}))
time.sleep(5)
print(gql("mutation($i:ID!,$m:[MoveInput!]!){productReorderMedia(id:$i,moves:$m){mediaUserErrors{message}}}",{"i":P,"m":[{"id":i,"newPosition":str(k+1)} for k,i in enumerate(new)]}))
