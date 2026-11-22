import json,subprocess,urllib.request
tok=subprocess.check_output("source ~/Taurra/Docs/shopify-token.sh && taurra_token",shell=True,executable='/bin/zsh').decode().strip()
URL="https://meks3s-ff.myshopify.com/admin/api/2025-07/themes/193475608946/assets.json"
src="/Users/nadilperera/Taurra/Website/shrine-work/sections/taurra-face-reviews.liquid"
body={"asset":{"key":"sections/taurra-face-reviews.liquid","value":open(src).read()}}
r=urllib.request.Request(URL,json.dumps(body).encode(),{"X-Shopify-Access-Token":tok,"Content-Type":"application/json"},method="PUT")
d=json.load(urllib.request.urlopen(r))
a=d.get("asset",{})
print("pushed:",a.get("key"),"updated:",a.get("updated_at"),"size:",a.get("size"))
