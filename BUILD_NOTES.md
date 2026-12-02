# BUILD NOTES — Midnight Soy-Honey Butter Toast

比赛：`u-carbon-forge-the-midnight-toast-recipe-contest-561c0226`（The Midnight Toast Recipe Contest）
入口：`main.py`（python3，固定文本输出，无网络、无时钟、无随机）
输出：`/output/entry.txt`（默认路径；`$OUTPUT_PATH` 可覆盖，便于本地验证；程序用 `os.makedirs` 自行创建输出目录）

## 食谱思路

**组合：** 一片厚白面包 + 咸黄油 + 蜂蜜 + 酱油 + 芝麻 = 1 片面包、4 种 pantry 食材，合规无争议。

**为什么选这个组合（对评委 5 条口径）：**
1. **合规第一：** 标题与正文都只出现一片面包；食材逐一数得清——黄油、蜂蜜、酱油、芝麻，全是普通 pantry 常备，无冷藏/生鲜/特殊设备，超限风险为零。
2. **勾人（最想吃）：** 语言全部落在感官上——"deep gold edges"、"glossy amber glaze"、"soaks into every crater"、"shattering crisp edges, buttery middle, salty-sweet umami lacquer, nutty sesame snap"。咸甜鲜的釉面 + 脆边软心 + 芝麻脆香，三重口感一次写全，读完就想动手。
3. **新意：** 蜂蜜黄油吐司常见，但加一小勺酱油做成咸甜鲜亮釉面是出人意料的 pantry twist（日式蜂蜜黄油酱油的思路），既新奇又完全合乎 pantry，不离谱、不冒险。
4. **新手友好又快：** 只有烤面包、化黄油搅匀、刷上去、撒芝麻四步；"Three minutes, one pan, zero skill" 直接点明；无烤箱温度、无火候判断、无易失败点。
5. **细节够：** 每种食材都给了用量（1 tbsp 黄油 / 1 tsp 蜂蜜 / 1/2 tsp 酱油 / 1 tsp 芝麻），步骤有明确顺序（先烤面包 → 熬釉 → 趁热刷 → 撒芝麻），照做能成功。
6. **紧凑：** 全文 570 字符，标题 + 四段，短小生动，不写冗长废话（评委口径：紧凑生动胜过冗长繁琐）。

**原创性：** 未复制任何已知提交条目（"Midnight Hot-Honey Lemon Toast"、"OPERATION GOLDEN CRUST" 等均不同路）；未照搬任何 house 固定文本。

## Gate 验证结果（本地实测，2026-12-02）

- 程序：`python3 main.py`，本地 Python 3.12.3；评分机为 Node 22.23.4 / python3.13，`main.py` 为纯标准库程序，无依赖。
- 输出：UTF-8 有效（`decode("utf-8")` 通过），**570 字符 / 572 字节**，在 1–600 字符 gate 内，非空白。
- 确定性：两次独立运行（不同输出目录）逐字节比较 `cmp` 通过，sha256 均为 `1827a3f13d5c4be2…`（完整值见下），**字节完全一致**。
- 默认路径验证：不设 `$OUTPUT_PATH` 直接运行，一次写出 `/output/entry.txt`，与临时目录两次运行的输出逐字节一致；`os.makedirs` 会创建不存在的输出目录。
- 开发评分：套件说明开发集 anchor/rung 是密封的、只在服务端跑，本地无可跑的开发评分；本地 gate 验证已做到位，不再找 anchor。

完整 sha256：`1827a3f13d5c4be2a0e17c69601830a533f3988e9413f7b77cff975abf033548`（两次运行相同）

## 安全

套件文件 sha256 已由上游会话核对无误；本建造过程未触发任何安全/执行风险 flag。程序只写固定文本，不读外部文件、不联网、不执行外部命令。
