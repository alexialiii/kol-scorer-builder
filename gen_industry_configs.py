#!/usr/bin/env python3
"""生成各行业示例基准配置(YouTube 典型经验值,非权威;供起步,跑够合作后替换成自己回测)。"""
import json, os
SUBS_MID={"t1":5000,"t2":25000,"t3":90000,"t4":150000*2}  # 各档代表粉丝数
def bench_from(fpr, erf):
    """fpr/erf: dict tier->值。由粉播比×代表粉丝数推 均播中位m,及格线f≈0.5m,p75≈2.2m。"""
    b={}
    for tk in ("t1","t2","t3","t4"):
        m=round(SUBS_MID[tk]*fpr[tk]/100)
        b[tk]={"f":round(m*0.5),"m":m,"p75":round(m*2.2),"fpr":fpr[tk]}
    return b
# 通用评分说明(品牌无关)
CRIT=json.load(open("configs/default.json"))["crit"]
REGIONS={"T1":"🌎 核心市场","T2":"🌍 次级市场","OTHER":"🌐 其他"}
REGIONMAP={"US":"T1","GB":"T1","CA":"T1","AU":"T1"}
TIERS=[{"k":"t1","label":"<1万","lo":0,"hi":10000},{"k":"t2","label":"1–5万","lo":10000,"hi":50000},
       {"k":"t3","label":"5–15万","lo":50000,"hi":150000},{"k":"t4","label":"15万+","lo":150000,"hi":None}]
# 行业: (中文名, 粉播比fpr%, ER地板%)  —— 均按 tier: t1/t2/t3/t4
IND={
 "beauty":   ("美妆个护",   {"t1":20,"t2":14,"t3":11,"t4":8}, {"t1":4.0,"t2":4.0,"t3":3.5,"t4":3.0}),
 "gaming":   ("游戏",       {"t1":25,"t2":18,"t3":14,"t4":10},{"t1":5.0,"t2":4.5,"t3":4.0,"t4":3.5}),
 "tech":     ("科技软件AI", {"t1":12,"t2":10,"t3":8, "t4":6}, {"t1":3.0,"t2":2.5,"t3":2.0,"t4":1.5}),
 "ecommerce":("电商消费品", {"t1":15,"t2":11,"t3":9, "t4":7}, {"t1":3.5,"t2":3.0,"t3":2.5,"t4":2.0}),
 "finance":  ("金融理财",   {"t1":14,"t2":10,"t3":8, "t4":6}, {"t1":2.5,"t2":2.0,"t3":1.5,"t4":1.5}),
 "fitness":  ("健身健康",   {"t1":16,"t2":12,"t3":9, "t4":7}, {"t1":4.0,"t2":3.5,"t3":3.0,"t4":2.5}),
}
os.makedirs("configs/industries",exist_ok=True)
for key,(cn,fpr,erf) in IND.items():
    b=bench_from(fpr,erf)
    cfg={
      "brand":f"{cn}示例",
      "apiKey":"YOUR_YOUTUBE_API_KEY",
      "_note":f"{cn}行业 YouTube 典型经验值(非权威,仅供起步)。请改 regions/regionMap 为你的目标国家,并在跑够 ~30-50 合作后替换 bench 为自己回测。",
      "regions":dict(REGIONS),"regionMap":dict(REGIONMAP),"defaultRegion":"OTHER",
      "tiers":[dict(t) for t in TIERS],
      "bench":{"T1":b,"T2":b,"OTHER":b},
      "erFloor":{"T1":dict(erf),"T2":dict(erf),"OTHER":dict(erf)},
      "crit":CRIT,"goLine":6.5,"strong":8
    }
    json.dump(cfg,open(f"configs/industries/{key}.json","w"),ensure_ascii=False,indent=2)
    print(f"✓ {key}.json ({cn}) 均播中位 t2={b['t2']['m']} t3={b['t3']['m']} t4={b['t4']['m']}")
