import json,subprocess,requests,time,os

tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
API="https://meks3s-ff.myshopify.com/admin/api/2025-07/graphql.json"
def gql(q,v=None):
    return requests.post(API,json={"query":q,"variables":v or {}},headers={"X-Shopify-Access-Token":tok}).json()

files = [
    ("/tmp/posters/vs5.jpg", "polish-poster-vs5.jpg", "Built for daily use poster"),
    ("/tmp/posters/vs6.jpg", "polish-poster-vs6.jpg", "Fully soaped up poster"),
    ("/tmp/posters/vs7.jpg", "polish-poster-vs7.jpg", "Why she left the loofah behind poster"),
    ("/tmp/posters/vs8.jpg", "polish-poster-vs8.jpg", "One material nothing to hide poster"),
    ("/tmp/posters/vs9.jpg", "polish-poster-vs9.jpg", "The reaction says it all poster"),
    ("/tmp/posters/vs10.jpg", "polish-poster-vs10.jpg", "Bathroom routine upgraded poster"),
]

results = {}
for path, fname, alt in files:
    size = os.path.getsize(path)
    t = gql("mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}",
            {"i":[{"filename":fname,"mimeType":"image/jpeg","httpMethod":"POST","resource":"IMAGE","fileSize":str(size)}]})['data']['stagedUploadsCreate']
    tg = t['stagedTargets'][0]
    form = {p['name']:p['value'] for p in tg['parameters']}
    r = requests.post(tg['url'], data=form, files={'file':(fname, open(path,'rb'), 'image/jpeg')})
    print(fname, 'staged POST:', r.status_code)
    f = gql("""mutation($s:String!,$fn:String!,$alt:String!){fileCreate(files:[{originalSource:$s,contentType:IMAGE,filename:$fn,alt:$alt}]){files{id fileStatus ... on MediaImage{image{url}}} userErrors{message}}}""",
            {"s":tg['resourceUrl'], "fn":fname, "alt":alt})
    print(json.dumps(f))
    fid = f['data']['fileCreate']['files'][0]['id']
    results[fname] = fid
    for i in range(10):
        rr = requests.post(API, json={"query":'query($id:ID!){node(id:$id){... on MediaImage{fileStatus image{url}}}}',"variables":{"id":fid}}, headers={"X-Shopify-Access-Token":tok}).json()
        n = rr['data']['node']
        if n.get('fileStatus') == 'READY' and n.get('image'):
            print(fname, 'READY', n['image']['url'])
            results[fname] = n['image']['url']
            break
        time.sleep(3)

print("---RESULTS---")
print(json.dumps(results, indent=2))
