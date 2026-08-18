---
name: kol-scorer-builder
version: "1.0.1"
description: |
  生成「达人/网红初筛打分器」——一个可离线运行的单文件 HTML 壳。把品牌自己的目标国家、YouTube API key、粉丝档基准(均播/粉播比/ER 阈值)、评分权重注入模板,产出该品牌专属的打分工具。贴 YouTube 频道链接自动预填 5 项,IG/TikTok 手填,8 项加权算 0-10 分判「建联及格线」。新品牌没有自己回测时,先用内置行业平均默认值起步。Claude 用这段描述判断是否匹配用户任务。
triggers:
  - 达人打分器
  - 网红打分器
  - KOL 打分器
  - 达人初筛
  - 红人初筛
  - influencer scorecard
  - kol scorer
  - creator screening tool
  - 打分器包成skill
  - 品牌专属打分器
tags:
  - 达人营销
  - KOL
  - influencer-marketing
  - 工具生成
author: alexia
credentials:
  - key: YOUTUBE_API_KEY
    description: YouTube Data API v3 key(用于贴链接自动抓取粉丝/均播/ER/更新/评论);不填则只能手填,评分逻辑仍完整
    required: false
---

# KOL Scorer Builder

把「达人初筛打分器」做成品牌无关的壳:**引擎/UI/YouTube 抓取逻辑是共用的,基准数据和目标市场是每个品牌自己的**。给定一个品牌的配置,产出一个双击即用的单文件 HTML。

## What this skill does

- 读一份品牌配置 JSON → 注入 `scorer_template.html` → 产出 `<品牌>-达人打分器.html`(纯离线单文件,双击浏览器打开即用)。
- 打分器功能:贴 YouTube 频道链接 → 自动预填 5 项(均播/ER/粉丝甜区/更新频率/评论质量);IG/TikTok 手填粉丝·均播·ER 后自动算 3 项;共 **8 项加权、满分 10**,≥6.5 为建联及格线。附 CPM 砍价关。
- 品牌可自定义的一切:**目标国家分组**、API key、各粉丝档基准(均播中位/P25 及格线/粉播比/ER 地板)、8 项权重、画像判定文案、及格线阈值。

## When to use

- 有人想要一个达人/网红初筛打分工具,或想把现有的达人打分器**复用给别的品牌**。
- 关键词:达人打分器 / KOL scorer / 红人初筛 / 品牌专属打分器。

## ⚠️ 每个品牌两点必须自定义(否则算出来是错的)

1. **目标国家不同** —— 招聘品牌 focus 美/英,电商品牌可能 focus 巴西/墨西哥。地区分组由 `regions` + `regionMap` 完全定义,**不要照搬示例模板的 T1/T2/OTHER**。`regionMap` 决定"贴链接后按频道所在国自动落到哪个地区桶",`bench`/`erFloor` 按桶取基准。
2. **基准数据不同** —— 均播/粉播比/ER 阈值来自各品牌自己的投放回测。没有回测的新品牌先用 `configs/default.json` 的**行业平均值**起步,**跑够 ~30-50 个合作后务必替换成自己的数据**(默认值只是让工具能先跑起来)。

## Usage

### 1. 收集品牌输入(缺就先问)
- 品牌名
- **focus 的国家/市场**(必问)→ 归成 2-3 个地区桶,写进 `regions`(桶→显示名)和 `regionMap`(国家码→桶)
- **YouTube API key —— 安装者自己的**(可选;没有就只走手填)。**repo 里不存任何 key**,构建时从环境变量注入:`export YOUTUBE_API_KEY=AIza...`(Grimoire 会把该凭证自动注入同名环境变量)。优先级:环境变量 > 配置 apiKey 字段 > 占位符。**绝不要把别人的 key 写进 configs 提交。**
- 是否有自己的回测基准?有 → 用他们的数字;没有 → 用 `configs/default.json`

### 2. 写配置
复制 `configs/default.json`,或挑一份最接近的行业模板 `configs/industries/{beauty|gaming|tech|ecommerce|finance|fitness}.json` 起步(YouTube 典型经验值,非权威,有自己回测就替换)。字段:
- `brand` `apiKey` `goLine`(建联线,默认 6.5)`strong`(强推线,默认 8)
- `regions` `regionMap` `defaultRegion` —— 目标市场,见上「必须自定义」
- `tiers` —— 粉丝分档(默认 <1万/1-5万/5-15万/15万+;`hi:null` 表示无上限)
- `bench[地区][档]` = `{f:P25及格均播, m:均播中位, p75, fpr:粉播比%}`
- `erFloor[地区][档]` = ER 地板(%)
- `crit` —— 8 项 `{k,t,w:权重,tag,th:判定说明HTML}`;权重和是 10(前三项 vert/aud/face 占 6 分最重)

### 3. 生成
```bash
export YOUTUBE_API_KEY=AIza...        # 安装者自己的 key;不设则只手填
python3 build_scorer.py configs/<品牌>.json
```
产出 `<品牌>-达人打分器.html`。`build_scorer.py` 会校验 bench/erFloor 覆盖所有 地区×档位,apiKey 缺失时给出提醒。把 HTML 发给品牌,本地双击即用。

## Common gotchas

- **claude.ai 在线版无法抓取** YouTube(跨域),必须把 HTML 下到本地双击打开才有自动抓取;手填流程在线也能用。
- **YouTube API 配额**:commentThreads 每视频 1 单位;小号/纯 Shorts/新号常常 0 评论,这是正常的,页面会显示"扫描 N 条未取到评论 → 评论质量请手点",不是坏了。
- **IG / TikTok 无自动抓取**:贴链接那步跳过,直接手填粉丝/均播/ER,再手点 频道内容/受众/真人/更新/评论。
- **默认基准是占位**:`configs/default.json` 是通用经验值(粉播比 t1~12%→t4~6% 递减推的均播),只为让新品牌先跑起来,别当权威阈值,有自己回测就替换。
- **key 会明文出现在产出的 HTML 里**(纯前端单文件,查看源码可见)。所以 ①repo/configs 里绝不存真实 key(只从环境变量注入);②每个品牌用自己的 key 出自己的 HTML,别把带 A 品牌 key 的文件发给 B;③给出去的 key 在 Google Cloud 里限制成只能调 YouTube Data API v3。
- **改了模板要重跑** `build_scorer.py` 才会生效到各品牌 HTML。
