# Clink 小鹤双拼 CIME 验证包（诊断版）
非官方。目标：验证简体小鹤双拼是否调用社区 CIME，而非使用灰色插件候选。
## 组成
- `Lexicons/zh.clex`：官方中文基础词典，Git blob SHA 45f641dc7316f5a68ed431b73398bc2576bb5278，未修改。
- `Lexicons/zh.cime`：v0.1.1 纯汉字诊断表；雾凇小样仍保留供后续转换，不含用户输入记录。
- `source/rime-ice-ext-sample.dict.yaml`：雾凇拼音 ext 词库版本 2026-12-12 的前 65 行；源文件 blob ac77e2465ba277780581928ffc6601baf89751ad。来源 https://github.com/iDvel/rime-ice/blob/main/cn_dicts/ext.dict.yaml
- `source/zh-ime.tsv`：转换后的 CIME 读取表。
- `tools/convert-rime.py`：可处理有拼音、词频的 Rime TSV；同音按源频率降序，每个完整读音最多 16 个。
- 官方构建、检验工具（Clink-only 许可证）；GPL-3.0 数据及独立转换脚本遵循 GPL-3.0。见 licenses/，各自适用，不改变第三方许可。官方参考：https://github.com/anti-ltd/clink-language-packs
## 本地构建
```
python3 tools/build-ime-table.py zh source/zh-ime.tsv
python3 tools/validate-pack.py zh
```
## v0.1.1 最小诊断（非日用词库）
仅含四个读音键和六个纯汉字哨兵；移除 v0.1.0 标点诊断和整个样本的候选覆盖。保留官方基础 CLEX 字节不变。CIME 官方文档说明候选无需与读音同音或同长度；按整串匹配，用户已学习的词优先于表内候选，表内顺序优先模型候选。此版不提供新的组句模型。

安装：Clink → General/通用 → Repositories/仓库 → 已有 der035/clink-xiaohe-lexicon → Languages/语言 → 社区简体中文，确认 v0.1.1 已安装。关闭自定义词库插件，切走键盘再切回。先用全拼对照，再切回小鹤双拼，不修改原布局。

| 模式 | 手动键入（不留空格、不提前上屏） | 解码路径哨兵 | 原码路径哨兵 |
|---|---|---|---|
| 全拼 | xiaoheceshi | 青鹤校验甲、青鹤校验丙 | 不适用 |
| 小鹤双拼 | xnheceui | 青鹤校验甲、青鹤校验丙 | 青鹤校验乙、青鹤校验丁 |
| 全拼（复核） | zidianyanshi | 橙光校验甲 | 不适用 |
| 小鹤双拼（复核） | zidmyjui | 橙光校验甲 | 橙光校验乙 |

以上为人工诊断词，不是实际词频，不应用于常规输入。全拼对照不通过，不能断言双拼不支持，应先确认版本、社区包启用状态与简体 QWERTY 布局。全拼通过而双拼两种哨兵均不出现，才有证据表明当前双拼路径未读取 CIME。成功后再从雾凇词库筛选真实缺词、每个读音少量高权重候选，避免整库覆盖模型。结束后切回官方语言包。

构建本版本（不要重新运行旧 --probe 参数）：
```
python3 tools/build-ime-table.py zh source/zh-ime.tsv
python3 tools/validate-pack.py zh
```
