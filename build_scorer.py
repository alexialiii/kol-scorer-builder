#!/usr/bin/env python3
"""把品牌配置(JSON)注入打分器模板,产出单文件 HTML。

API key 由安装者自己提供,repo 里不存 key:
  export YOUTUBE_API_KEY=AIza...          # 你自己的 key(Grimoire 凭证也会注入这个环境变量)
  python3 build_scorer.py configs/default.json
优先级:环境变量 YOUTUBE_API_KEY > 配置里的 apiKey 字段 > 占位符(仅手填)。

用法:
  python3 build_scorer.py configs/default.json               # 用默认值出壳
  python3 build_scorer.py configs/industries/tech.json out.html  # 指定输出名
"""
import json, sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
REQ=("brand","regions","regionMap","tiers","bench","erFloor","crit","goLine","strong")
def main():
    cfg_path=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,"configs/default.json")
    cfg=json.load(open(cfg_path,encoding="utf-8"))
    miss=[k for k in REQ if k not in cfg]
    if miss: sys.exit("配置缺字段: "+", ".join(miss))
    # API key:环境变量优先(安装者自己的 key),repo 配置里不该存真实 key
    cfg["apiKey"]=os.environ.get("YOUTUBE_API_KEY") or cfg.get("apiKey") or "YOUR_YOUTUBE_API_KEY"
    # 校验 bench/erFloor 覆盖所有 region×tier
    tks=[t["k"] for t in cfg["tiers"]]
    for r in cfg["regions"]:
        for src in ("bench","erFloor"):
            if r not in cfg[src]: sys.exit(f"{src} 缺地区 {r}")
            for tk in tks:
                if tk not in cfg[src][r]: sys.exit(f"{src}[{r}] 缺档位 {tk}")
    if cfg["apiKey"] in ("","YOUR_YOUTUBE_API_KEY"):
        print("⚠️  apiKey 是占位符 → 自动抓取不可用(IG/TT手填流程仍完整可用)")
    tpl=open(os.path.join(HERE,"scorer_template.html"),encoding="utf-8").read()
    html=tpl.replace("__CONFIG_JSON__", json.dumps(cfg,ensure_ascii=False))
    out=sys.argv[2] if len(sys.argv)>2 else f"{cfg['brand']}-达人打分器.html"
    open(out,"w",encoding="utf-8").write(html)
    print("✓ 生成:",out,f"({len(html)} 字节, {len(cfg['crit'])} 项评分, 地区 {list(cfg['regions'])})")
if __name__=="__main__": main()
