# 摩西五经 Pentateuch-20270102-v11.0.0-GROKstudy

**欧陆改革宗正统视角的摩西五经（创世记 · 出埃及记 · 利未记 · 民数记 · 申命记）研读网站**：全本圣经视野 → 逐卷深读；时间线、故事线、地理地图、真实历史背景、古代近东文化、圣经神学与圣约神学；三项联合信条（海德堡要理问答、比利时信条、多特信经）与三大公教会信经原文逐字引自 [ccifellowship.org](https://ccifellowship.org)。

当前版本：**v11.0.0**（2027-01-02 08:21 PST (UTC-8)）。

## 🌐 在线访问（v11.0.0）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/ |
| Surge | https://pentateuch-20270102-v11-grokstudy.surge.sh |
| Netlify | https://pentateuch-20270102-v11-grokstudy.netlify.app |

- 仓库：https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy
- 本版发布：https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v11.0.0-20270102

## 📚 页面（12 页）

| 页面 | 内容 |
|---|---|
| index.html 摩西五经 | 直入核心全景、五经基督预表全景图（12大预表可点击跳章）、五卷一览、故事与时间线、分支连线思维导图、海德堡读法、新约如何使用五经 |
| genesis.html 创世记 | 编号篇章、toledot 大纲、关键字与基督预表、近东 / 亚伯拉罕 / 约瑟地图、信条原文 |
| exodus.html 出埃及记 | 会幕路径（由外到内）、关键字、路线诸说、十灾与西奈之约 |
| leviticus.html 利未记 | 五祭、节期年历、关键字、会幕空间与圣洁 |
| numbers.html 民数记 | 旷野悖逆模式、两次普查、加低斯与外约旦 |
| deuteronomy.html 申命记 | 宗主条约结构、示玛、关键字、圣约更新 |
| covenant.html 圣约神学 | 救赎 / 工作 / 恩典之约，律法三重功用与三类划分 |
| creeds.html 三大信经 | 三大公教会信经原文 + 深度比较 |
| confessions.html 信条对照 | 主题对照；十诫与海德堡主日34–44（CCI 原文）；西敏斯特仅作要旨 |
| atlas.html 地图·时间线 | 情景图 + 地理底图 + 9 源实时地图，历史与文化，总时间线 |
| memory.html 记忆 | 标记图例、数字记忆、翻转卡与测验 |
| sources.html 导读与来源 | 逐字核对报告、参考网站、版本记录、希伯来关键词术语表、使用指南与阅读路线 |

各模块页首有「图标记忆地图」（五种模式可切换：一屏图块 / 完整标题 / 结构分段 / 圣约与基督脉络 / 关键词谱）。一屏模式短标题完整显示、不截断。各页最底部有可折叠的「资料来源与说明」。正文中的经文出处可点击，弹出或在手机上滑出【和合本修订版（2010）】；引文框仍按和合本核对。

## ✅ 引文与经文

- 信条/信经引文共 166 处，2027-01-02 08:21 PST (UTC-8) 对 ccifellowship.org 56 个实时页面逐字核对：**166/166 通过**；全站共 **3,364 处**可点击经文引用（含单节、单章、多章范围与多章列表，离线打包 49 卷 463 章 13,739 节和合本修订版 2010，0 缺失，支持 6 源切换与自动回退本地）。
- 经文出处共链接 **3340** 处（1626 个不重复引用，涵盖单节/节段、单章如「创3」、多章范围如「创6–8」及多章列表如「创5、10、11、36」）；离线完整打包 **463** 章 **13,739** 节和合本修订版 2010（49 卷，含全部摩西五经 187 章，0 缺失，100% 可弹出；林后13:14 优雅展示第13节并附合节说明），并支持 4 个圣经来源切换与断网自动回退本地零失败兜底。
- 西敏斯特标准仅以「要旨」形式概述，不作逐字引用。

## 🛠 构建

```bash
cd build && python3 build.py   # 生成 site/（含 RCUV JSON 与样式脚本）
python3 verify.py              # 实时核对信条引文 → verify.json，再次 build 写入 sources.html
```

请勿把 `site/CNAME` 提交进仓库。部署 Surge 时请从单独的副本目录发布。

## 📝 更新说明 / 版本记录

| 版本 | 日期（北京时间 UTC+8） | 说明 | 部署 |
|---|---|---|---|
| v11.0.0（v11.0.0-20270102） | 2027-01-02 | 深度细节排查与零冲突精修：① 修复 `index.html` 基督预表全景图中 12 处章节跳转失效锚点（`#ch-gen-3` → `#ch-3` 等），全站 0 断链；② 修复 2 处离线情景示意图 SVG 文字重叠（《出埃及主路线》与《族长时代的迦南》），全站 33 幅大型矢量图 0 重叠 0 裁切，并为 8 套浅色纸感主题下的深底矢量图增配博物馆烫金画框；③ 右上角唯一设置图标 `#tpop` 升级为四标签页控制中心（🎨 主题 / 🖍️ 标记 / 📖 圣经 / 👁️ 辅助）+ 顶部常驻搜索与顶栏自动隐藏开关，面板高度由 1,745px 压缩至 606px，一键直达免长滚，并在「辅助」中新增阅读版宽切换（100% 全宽 / 适中聚拢）；④ 全量排查 16 套主题 UI 及 16×12×12（2,304 组）标记系统×配色对比度，修复羊皮纸徽章、星空深蓝经文链接与点击激活态 `.vr.on` 对比度，实现全站 0 色彩冲突（均 ≥ 4.5:1）；⑤ 166/166 CCI 原文核对通过、3,364 处经文 0 缺失、9 宽度×12 页零溢出、36/36 顶栏下拉正常、4 倍降速模拟手机 60 fps。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge v11](https://pentateuch-20270102-v11-grokstudy.surge.sh) · [Netlify v11](https://pentateuch-20270102-v11-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v11.0.0-20270102) |
| v10.0.0（v10.0.0-20270101） | 2027-01-01 | 吸收海德堡与全本圣经站近期优化并 100% 定制于摩西五经：① 右上角唯一设置图标收纳全站搜索、顶栏自动隐藏开关、阅读辅助（字号/行距/护眼暖光/专注聚焦/一键重置）、6 个简体中文圣经来源切换与本地零失败兜底；② 扩充至 16 套高对比精致配色主题（8 浅色纸感 + 8 深色夜读，默认「羊皮纸」，最小对比度 12.76）；③ 升级 12 套差异化标记系统（+纯净无标）× 12 套独立标记配色（144 种组合），全量 `box-decoration-break: clone` 防折行撕裂，加入严格词边界守卫（杜绝「审判中保存→中保」「大约/约主前/约瑟→约」误标）；④ 补齐 callout 框内经文弹窗（全站 3,364 处 100% 可点）；⑤ 166/166 CCI 原文核对通过、9 宽度×12 页零溢出、4 倍降速模拟手机 61 fps。 | [Surge v10](https://pentateuch-20270101-v10-grokstudy.surge.sh) · [Netlify v10](https://pentateuch-20270101-v10-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v10.0.0-20270101) |
| v9.1.0（v9.1.0-20270102） | 2027-01-02 | 主题系统升级至 **12 套精致高对比主题**（6 套纸感日间：羊皮纸、晨曦米白、翡翠森林、水墨朱砂、青瓷天青、素笺淡霞 + 6 套护眼夜读：星空深蓝、葡萄紫金、海洋蔚蓝、松烟墨夜、胡桃书房、高对比护眼），并将**羊皮纸（parchment）设为全站默认打开主题**（零闪屏直出古卷暖底，12 套正文对比度均达 12.76–19.15:1 超 WCAG AAA 标准），每套按钮继续使用自身配色作底纹；完整保留 v9 右上角单主题图标、顶栏自动隐藏、3,340 处全站经文弹出（含单章/多章标签页）与 4 圣经来源自动回退；166/166 信条原文核对通过，9 宽度 × 12 页零溢出、4 倍降速手机 61fps。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge v9.1](https://pentateuch-20270102-v91-grokstudy.surge.sh) · [Netlify v9.1](https://pentateuch-20270102-v91-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v9.1.0-20270102) |
| v9.0.0（v9.0.0-20270102） | 2027-01-02 | 右上角精简为仅保留单主题图标 `🎨`，将全站搜索、顶部导航自动隐藏开关、4 个圣经来源切换（本地 RCUV 2010 离线兜底 / 信望爱 RCUV / 信望爱和合本 CUV / Bolls 全球节点）、8 套配色主题与 10+1 套语义标记全部统一收纳进 Body-Portal 控制中心面板；新增 GPU 丝滑顶部导航自动隐藏（向下滚动自动收起、向上滚动/回到顶部/桌面顶边悬停顺滑呼出，菜单或搜索打开时智能暂停，可在面板内切换常驻固定）；全面升级全站 12 页经文引用识别至 3,340 处（涵盖单章如 `创3`、多章范围如 `创6–8`/`出19–24`、多章列表如 `创5、10、11、36`/`利18、20`），完整离线打包 463 章 13,739 节和合本修订版 2010（0 缺失、100% 可解析），多章弹窗支持顶部章节标签页切换，在线源失败自动回退本地并显示来源徽标；166/166 信条原文在线核对通过，9 宽度 × 12 页零溢出、36/36 顶栏下拉正常、4 倍降速手机 61fps。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge v9](https://pentateuch-20270102-v9-grokstudy.surge.sh) · [Netlify v9](https://pentateuch-20270102-v9-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v9.0.0-20270102) |
| v8.1.0（v8.1.0-20270101） | 2027-01-01 | 彻底修复顶部导航在真机 Safari / iOS 等浏览器下因 `.top` 的 `backdrop-filter` 与 `.nav` 的 `overflow-x:auto` 导致下拉菜单被裁切无反应的问题（全部 `.ndd` 下拉与 `#tpop` 外观面板改为 Body-Portal 独立挂载并精准定位，支持 Esc 与外部点击关闭）；参照海德堡 v15 深度升级：6 组两字顶栏菜单全部扩充为多条目编号直达菜单（含圣约/律法/神的名字/基督预表/时间线/近东文化/术语表/核对报告等），配色主题扩展至 8 套（新增葡萄紫金、海洋蔚蓝、水墨朱砂，每套按钮直接使用自身配色作底纹），10+1 语义标记按钮增补风格说明；6 组顶栏在 360–1440 六种宽度下 36/36 全通过点击展开与跳转验收，4 倍降速模拟手机 62fps。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge v8.1](https://pentateuch-20270101-v81-grokstudy.surge.sh) · [Netlify v8.1](https://pentateuch-20270101-v81-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v8.1.0-20270101) |
| v8.0.0（v8.0.0-20270101） | 2027-01-01 | 全面吸收海德堡要理问答站近期优化并专为摩西五经定制升级：新增欧陆改革宗 6 类语义标记引擎（本质核心/圣约救赎/逻辑连接词/结构层次词/对照警诫/感恩回应，全站 3,075 处标记，全文始终完整可见）与 10 套差异化视觉风格 + 纯净无标开关（清雅荧光、神学彩墨、结构胶囊、双色底纹、手账划线、层级缩放、日系莫兰迪、高对比速背、古卷朱批、极简微光、纯净无标，快捷键 M 一键切换）；顶栏与手机端导航重构（6 组两字精炼导航：五经/圣约/相信/背景/记忆/资料，手机端直达不溢出，移除左上角品牌标题与 A+/A-/遮盖背诵等干扰控件，标题与版本号移至页底）；主题按钮直接以各主题自身配色作底纹；全站 100% 横向铺满并去除硕大顶部横幅，所有折叠箭头同行，右下角快捷导航按钮改为小巧半透明若隐若现；新增构建期零源码泄露与零重复 SVG ID 门禁；166/166 信条原文在线核对通过，9 宽度两轮 Playwright 多设备 QA 与 4 倍降速手机 61fps 验收通过。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge v8](https://pentateuch-20270101-v8-grokstudy.surge.sh) · [Netlify v8](https://pentateuch-20270101-v8-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v8.0.0-20270101) |
| v7.0.0（v7.0.0-20261226） | 2026-12-26 | 参照全本圣经参考站全面重构导航（顶部四组下拉导航、可一键隐藏/恢复顶栏、与正文 一、/1.1/1.1.1 100% 同步的三级图标目录、1/2/3/全部层级展开、浮动快捷导航 FAB、面包屑、三要点条与 5 套高对比主题）；首页更名为「摩西五经」直入核心研读并将使用指南移至「导读与来源」末尾；全站清理影响阅读的冗余括号注释；新增《五经中的基督预表全景》（12 可点击节点）、《摩西律法的三重区分与三重功用》流程图、《十诫两块法版与海德堡感恩对照》矢量图，升级思维导图分支连线；全站 2,669 处经文弹窗与 4 倍降速模拟手机 61–62fps 顺滑体验通过两轮多设备 QA。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge v7](https://pentateuch-20261226-v7-grokstudy.surge.sh) · [Netlify v7](https://pentateuch-20261226-v7-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v7.0.0-20261226) |
| v6.0.0（v6.0.0-20261225） | 2026-12-25 | 新增五卷共 187 章逐章导读与精准章级锚点跳转（#ch-N）、每卷罪—救赎—感恩讨论题与参考要点、24 词希伯来关键词与神学术语表、全站搜索（473 条索引）、神的名字专题、创世记上古与十二支派可点击家谱图、利未记礼仪年历环形图、三项联合信条 × 五经主题总矩阵；新增 3 幅专用离线情景示意图（族长时代的迦南、出埃及主路线、毗斯迦山顶眺望）与页内可缩放/拖动示意图灯箱；信经 36 图块精准跳至对应条文；修复关键词谱两位数章号拆行、统一目录与正文编号（含十一/十二、去重资料说明）、图例全移至页底、浅色模式 WCAG AAA 对比度、打印白底展开与桌面经文弹窗避让目录栏。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge v6](https://pentateuch-20261225-v6-grokstudy.surge.sh) · [Netlify v6](https://pentateuch-20261225-v6-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v6.0.0-20261225) |
| v5.0.0（v5.0.0-20261129） | 2026-11-29 | 各模块增加可切换五种模式的图标记忆地图（一屏图块完整短标题、不截断；可点开要点或跳到段落）；五卷按章图块（创50/出40/利27/民36/申34），以及总览、圣约、信经条目、十三主题、地图与时间线、记忆中心、来源；图块与切换使用 GPU 动画并尊重减少动态。 | [Pages](https://07-je-grok-love-personal-20260928.github.io/Pentateuch-Moses-Five-Books-GROKstudy/) · [Surge](https://pentateuch-20261129-v5-grokstudy.surge.sh) · [Netlify](https://pentateuch-20261129-v5-grokstudy.netlify.app) |
| v4.0.0（v4.0.0-20261129） | 2026-11-29 | 各页资料/核对/方法说明移至底部可折叠栏；经文出处可点击弹出和合本修订版（2010，离线打包）；增补关键字、会幕路径、悖逆模式、十诫与海德堡对照、新约引用；目录滚动时当前篇章置顶、其余收至一级；滚动再优化。 | [Surge v4](https://pentateuch-20261129-v4-grokstudy.surge.sh) · [Netlify v4](https://pentateuch-20261129-v4-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v4.0.0-20261129) |
| v3.0.0（v3.0.0-20261114） | 2026-11-14 | 三级可折叠全站目录，目录可拖动改宽并记住宽度；滚动高亮并自动展开当前分支；章节编号与结构整理；滚动与动画优化。 | [Surge v3](https://pentateuch-20261114-v3-grokstudy.surge.sh) · [Netlify v3](https://pentateuch-20261114-v3-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v3.0.0-20261114) |
| v2.0.0（v2.0.0-20261114） | 2026-11-14 | 新增多幅地图与离线情景示意图；实时地图可切换 9 种全球底图并自动换源；笔记标记与图例；圣经工程普通话概述；性能与配色优化。 | [Surge v2](https://pentateuch-20261114-v2-grokstudy.surge.sh) · [Netlify v2](https://pentateuch-20261114-v2-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v2.0.0-20261114) |
| v1.0.0（v1.0.0-20261023） | 2026-10-23 | 首次发布：12 页、地图、三大信经背诵与比较、HC/BC/DT 逐字引文实时核对、闪卡与测验。 | [Surge v1](https://pentateuch-20261023-v1-grokstudy.surge.sh) · [Netlify v1](https://pentateuch-20261023-v1-grokstudy.netlify.app) · [Release](https://github.com/07-Je-Grok-Love-Personal-20260928/Pentateuch-Moses-Five-Books-GROKstudy/releases/tag/v1.0.0-20261023) |
