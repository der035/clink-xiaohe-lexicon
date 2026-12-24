# Clink 小鹤双拼 CIME 验证包（诊断版）
非官方。目标：验证简体小鹤双拼是否调用社区 CIME，而非使用灰色插件候选。
## 组成
- `Lexicons/zh.clex`：官方中文基础词典，Git blob SHA 45f641dc7316f5a68ed431b73398bc2576bb5278，未修改。
- `Lexicons/zh.cime`：由雾凇拼音 ext 词库小样转换；包含两组可识别的诊断标记以及两条手工追加词；不含用户输入记录。
- `source/rime-ice-ext-sample.dict.yaml`：雾凇拼音 ext 词库版本 2026-12-12 的前 65 行；源文件 blob ac77e2465ba277780581928ffc6601baf89751ad。来源 https://github.com/iDvel/rime-ice/blob/main/cn_dicts/ext.dict.yaml
- `source/zh-ime.tsv`：转换后的 CIME 读取表。
- `tools/convert-rime.py`：可处理有拼音、词频的 Rime TSV；同音按源频率降序，每个完整读音最多 16 个。
- 官方构建、检验工具（Clink-only 许可证）；GPL-3.0 数据及独立转换脚本遵循 GPL-3.0。见 licenses/，各自适用，不改变第三方许可。官方参考：https://github.com/anti-ltd/clink-language-packs
## 本地构建
```
python3 tools/convert-rime.py source/rime-ice-ext-sample.dict.yaml --output source/zh-ime.tsv --probe
python3 tools/build-ime-table.py zh source/zh-ime.tsv
python3 tools/validate-pack.py zh
```
## 安装与验证
此 ZIP 是构建文件，不是 .clinkplugin 或 .clinkconfig。Clink 要求公开 GitHub Release 及官方格式的 manifest；安装时在 Clink 应用 → 仓库添加 https://github.com/der035/clink-xiaohe-lexicon，再在语言 → 社区安装简体中文。此包暂未包含官方可选预测模型和表情元数据；仅作为短期诊断使用。保留原配置备份，验证后切回官方语言包。
1. 关闭之前词库插件，避免干扰。
2. 简体全拼：手动输入 abasiwangchao，预期出现「阿拔斯王朝【全拼表】」；再输入 abalaqiya，预期出现「阿巴拉契亚【全拼表】」。
3. 简体小鹤双拼：手动输入 aabasiwhic 或 aabalaqiya。
4. 若出现「【全拼表】」，说明双拼调用的是解码后的全拼表；若出现「【双拼码表】」，说明调用原码表；若两者都未出现而全拼对照通过，则说明当前双拼没有接入这一 CIME 入口。
5. 点候选验证上屏并看是否为普通候选颜色；不要把诊断标签当日常词库使用。
官方说明：CIME 只明确支持简体 QWERTY 拼音，整条读音匹配，而非词级动态组句。真机未测试。后续正式库只使用验证成功的读取方式，删除所有诊断标记。
