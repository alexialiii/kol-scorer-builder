# 达人 / 网红初筛打分器 · 生成器 (KOL Scorer Builder)

把一套达人初筛打分器做成**品牌无关的壳**:引擎 / UI / YouTube 自动抓取是共用的,**目标国家和基准数据是每个品牌自己的**。填一份配置 → 生成一个双击即用的**离线单文件 HTML**。

- 贴 YouTube 频道链接 → 自动预填 5 项(均播 / ER / 粉丝甜区 / 更新频率 / 评论质量)
- IG / TikTok → 手填粉丝·均播·ER,自动算 3 项
- 共 **8 项加权、满分 10**,≥6.5 = 建联及格线;附 CPM 砍价关

## 你需要什么

- **Python 3**(只用标准库,无需 pip install)
- **自己的 YouTube Data API v3 key**(可选)——只有贴 YouTube 链接自动抓取才需要;不填也能用(纯手填)。去 Google Cloud Console 开 YouTube Data API v3 拿一个,**建议限制成只能调这个 API**。

> ⚠️ 本仓库**不含任何 key**。key 在你本地构建时注入,只会出现在你自己生成的 HTML 里。

## 三步上手

```bash
# 1) (可选) 放你自己的 key —— 不设就只走手填
export YOUTUBE_API_KEY=AIza...你自己的key

# 2) 生成(先用内置行业平均默认值试跑)
python3 build_scorer.py configs/default.json

# 3) 双击产出的 “示例品牌-达人打分器.html”,浏览器打开即用
```

做自己的品牌:复制 `configs/default.json` 改成 `configs/你的品牌.json`,再 `python3 build_scorer.py configs/你的品牌.json`。

## 每个品牌必须改的两点(否则分数是错的)

1. **目标国家不同** —— 地区分组完全自定义,别照搬别人的:
   - `regions`:地区桶 → 显示名,如 `{"T1":"🌎 英语区","LATAM":"🌎 拉美"}`
   - `regionMap`:国家码 → 桶,如 `{"US":"T1","GB":"T1","BR":"LATAM","MX":"LATAM"}`(决定"贴链接后按频道所在国自动落到哪个桶")
   - `bench` / `erFloor`:每个桶一套基准
2. **基准数据不同** —— 均播 / 粉播比 / ER 阈值来自各品牌自己的投放回测。没有回测的新品牌先用 `configs/default.json`(行业平均经验值),**跑够 ~30-50 个合作后务必换成自己的数据**。

## 配置字段

见 `configs/default.json`(通用起点)和 `configs/industries/`(美妆/游戏/科技软件/电商/金融/健身 六个行业模板,YouTube 典型经验值)。

| 字段 | 说明 |
|---|---|
| `brand` | 品牌名(也是产出文件名) |
| `apiKey` | 留 `YOUR_YOUTUBE_API_KEY`;真实 key 走环境变量,别写进这里提交 |
| `regions` / `regionMap` / `defaultRegion` | 目标市场,见上 |
| `tiers` | 粉丝分档(默认 <1万/1-5万/5-15万/15万+;`hi:null`=无上限) |
| `bench[区][档]` | `{f:P25及格均播, m:均播中位, p75, fpr:粉播比%}` |
| `erFloor[区][档]` | ER 地板(%) |
| `crit` | 8 项 `{k,t,w:权重,tag,th:判定说明}`,权重和=10(前三 vert/aud/face 占 6 分) |
| `goLine` / `strong` | 建联线(6.5)/ 强推线(8) |

`build_scorer.py` 会校验 bench/erFloor 覆盖所有 地区×档位,key 缺失时提醒。key 优先级:环境变量 `YOUTUBE_API_KEY` > 配置 `apiKey` > 占位符。

## 注意事项

- **本地双击才能自动抓取**:YouTube API 是浏览器直连,claude.ai 等在线环境跨域抓不了;把 HTML 下到本地打开即可。手填流程在线也能用。
- **key 会明文出现在产出 HTML 里**(纯前端限制):每个品牌用自己的 key 出自己的文件,别把带 A 品牌 key 的 HTML 发给 B;给出去的 key 在 Cloud 里限制成只能调 YouTube Data API v3。
- **小号/纯 Shorts/新号常 0 评论**:属正常,页面会显示"扫描 N 条未取到评论 → 评论质量请手点",不是坏了。
- **API 配额**:默认 1 万单位/天,每抓一个达人 ≈ 13 单位(约 750 个/天)。
- **改了 `scorer_template.html` 要重跑** `build_scorer.py` 才生效。

## 文件结构

```
kol-scorer-builder/
├── README.md              本文件
├── SKILL.md               Claude Code / 公司 skill-hub 用的元数据+流程
├── build_scorer.py        注入器:配置JSON → 单文件HTML(纯标准库)
├── scorer_template.html   壳:引擎/UI/YouTube抓取(不含品牌数据、不含key)
├── gen_industry_configs.py  行业模板生成器(可选,透明可复现)
└── configs/
    ├── default.json       通用默认值(新品牌起步)
    └── industries/        6 个行业模板:beauty/gaming/tech/ecommerce/finance/fitness
```

> 所有基准都是 YouTube 典型经验值,不含任何品牌的真实回测数据。跑够合作后请替换成自己的。
