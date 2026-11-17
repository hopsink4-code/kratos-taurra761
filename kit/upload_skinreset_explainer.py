import json,subprocess,requests,time,os
tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
API="https://meks3s-ff.myshopify.com/admin/api/2025-07/graphql.json"
def gql(q,v=None):
    return requests.post(API,json={"query":q,"variables":v or {}},headers={"X-Shopify-Access-Token":tok}).json()

# 1) Upload video
P="/Users/nadilperera/Taurra/Research/ad-assets-handoff/skinreset_video_4k.mp4"
size=os.path.getsize(P)
t=gql("mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}",{"i":[{"filename":"polish-skinreset-explainer.mp4","mimeType":"video/mp4","httpMethod":"POST","resource":"VIDEO","fileSize":str(size)}]})['data']['stagedUploadsCreate']
tg=t['stagedTargets'][0]
form={p['name']:p['value'] for p in tg['parameters']}
r=requests.post(tg['url'],data=form,files={'file':('polish-skinreset-explainer.mp4',open(P,'rb'),'video/mp4')})
print('video staged POST:',r.status_code)
f=gql("""mutation($s:String!){fileCreate(files:[{originalSource:$s,contentType:VIDEO,filename:"polish-skinreset-explainer.mp4",alt:"3D cutaway demo of The Polish lifting surface dead skin"}]){files{id fileStatus} userErrors{message}}}""",{"s":tg['resourceUrl']})
print(json.dumps(f))
fid = f['data']['fileCreate']['files'][0]['id']
print("VIDEO_FILE_ID:", fid)
video_sources = []
for i in range(30):
    rr=requests.post(API,json={"query":'query($id:ID!){node(id:$id){... on Video{fileStatus sources{url mimeType height}}}}',"variables":{"id":fid}},headers={"X-Shopify-Access-Token":tok}).json()
    n=rr['data']['node']
    print(n['fileStatus'], [(s['url'], s.get('height')) for s in n['sources']])
    if n['fileStatus']=='READY' and n['sources']:
        video_sources = n['sources']
        break
    time.sleep(8)

# 2) Upload poster image
PI="/tmp/skinreset_frames/poster.jpg"
isize=os.path.getsize(PI)
ti=gql("mutation($i:[StagedUploadInput!]!){stagedUploadsCreate(input:$i){stagedTargets{url resourceUrl parameters{name value}} userErrors{message}}}",{"i":[{"filename":"polish-skinreset-poster.jpg","mimeType":"image/jpeg","httpMethod":"POST","resource":"IMAGE","fileSize":str(isize)}]})['data']['stagedUploadsCreate']
tgi=ti['stagedTargets'][0]
formi={p['name']:p['value'] for p in tgi['parameters']}
ri=requests.post(tgi['url'],data=formi,files={'file':('polish-skinreset-poster.jpg',open(PI,'rb'),'image/jpeg')})
print('poster staged POST:', ri.status_code)
fi=gql("""mutation($s:String!){fileCreate(files:[{originalSource:$s,contentType:IMAGE,filename:"polish-skinreset-poster.jpg",alt:"Skin reset explainer poster"}]){files{id fileStatus ... on MediaImage{image{url}}} userErrors{message}}}""",{"s":tgi['resourceUrl']})
print(json.dumps(fi))
fiid = fi['data']['fileCreate']['files'][0]['id']
poster_url = None
for i in range(10):
    rr=requests.post(API,json={"query":'query($id:ID!){node(id:$id){... on MediaImage{fileStatus image{url}}}}',"variables":{"id":fiid}},headers={"X-Shopify-Access-Token":tok}).json()
    n=rr['data']['node']
    if n.get('fileStatus')=='READY' and n.get('image'):
        poster_url = n['image']['url']
        print('POSTER READY:', poster_url)
        break
    time.sleep(3)

print("---FINAL---")
print(json.dumps({"video_sources": video_sources, "poster_url": poster_url}, indent=2))
