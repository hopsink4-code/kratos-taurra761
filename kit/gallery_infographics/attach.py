import json,subprocess,urllib.request,sys,time
tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
API="https://meks3s-ff.myshopify.com/admin/api/2025-07/graphql.json"
def gql(q,v=None):
    r=urllib.request.Request(API,json.dumps({"query":q,"variables":v or {}}).encode(),{"X-Shopify-Access-Token":tok,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r))
    if 'errors' in d: print(d['errors'])
    return d['data']
kind=sys.argv[1]
P="gid://shopify/Product/15189587984754"
alts=["Gentle on skin, tough on grime — The Polish body scrubber with chevron bristles and soapy-hand grip","One scrubber, none of the usual problems — one-piece silicone, no replace cycle, no rough texture","Turn your shower into a reset — exfoliate, stimulate circulation, rinse in seconds","Built to last, not to be replaced — hangs to dry, dishwasher-safe","Made of one thing — one-piece silicone, nothing gets in, nothing grows","Works with any wash — body wash, bar soap, exfoliating scrubs"]
media=[{"originalSource":f"https://cdn.shopify.com/s/files/1/0996/9267/5442/files/gi_slide{i}_{kind}.png","mediaContentType":"IMAGE","alt":alts[i-1]} for i in range(1,7)]
d=gql("mutation($p:ID!,$m:[CreateMediaInput!]!){productCreateMedia(productId:$p,media:$m){media{id} mediaUserErrors{message}}}",{"p":P,"m":media})
print(d)
ids=[m['id'] for m in d['productCreateMedia']['media']]
time.sleep(15)
mv=[{"id":i,"newPosition":str(k+1)} for k,i in enumerate(ids)]
print(gql("mutation($i:ID!,$m:[MoveInput!]!){productReorderMedia(id:$i,moves:$m){job{id} mediaUserErrors{message}}}",{"i":P,"m":mv}))
json.dump(ids,open('/tmp/gi_build/media_ids_'+kind+'.json','w'))
