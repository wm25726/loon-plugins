# Loon 订阅规则

[分流配置片段](Remote-Rule.conf) 只包含 `[Remote Rule]`，需要在已有配置中使用。按表中顺序添加，同一行内只删除完全相同的规则。不要重复启用原订阅。

| 订阅 | 策略 | 来源 |
|---|---|---|
| [AdRules](https://adrules.top/adrules.list) | REJECT | [adrules.list](https://adrules.top/adrules.list) |
| [Block](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Block.lsr) | REJECT | [PCDN](https://loon.103516.xyz/Rule/PCDN.lsr)、[AWAvenueAdsRule](https://loon.103516.xyz/Rule/AWAvenueAdsRule.lsr) |
| [Media-Apple](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Media-Apple.lsr) | DIRECT | [Media-Direct](https://loon.103516.xyz/Rule/Media-Direct.lsr)、[Apple](https://loon.103516.xyz/Rule/Apple.lsr) |
| [AI](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/AI.lsr) | AI | [AI](https://loon.103516.xyz/Rule/AI.lsr) |
| [GitHub](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/GitHub.lsr) | GitHub | [GitHub](https://rule.kelee.one/Loon/GitHub.lsr) |
| [Microsoft](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Microsoft.lsr) | Microsoft | [Microsoft](https://rule.kelee.one/Loon/Microsoft.lsr) |
| [Google](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Google.lsr) | Google | [Google](https://rule.kelee.one/Loon/Google.lsr) |
| [Instagram](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Instagram.lsr) | Instagram | [Instagram](https://rule.kelee.one/Loon/Instagram.lsr) |
| [X](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/X.lsr) | X | [X](https://rule.kelee.one/Loon/Twitter.lsr) |
| [Telegram](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Telegram.lsr) | Telegram | [Telegram](https://rule.kelee.one/Loon/Telegram.lsr) |
| [YouTube](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/YouTube.lsr) | YouTube | [YouTube](https://rule.kelee.one/Loon/YouTube.lsr) |
| [Netflix](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Netflix.lsr) | Netflix | [Netflix](https://rule.kelee.one/Loon/Netflix.lsr) |
| [Global](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/Global.lsr) | United States | [Global](https://rule.kelee.one/Loon/Global.lsr) |
| [China](https://raw.githubusercontent.com/wm25726/loon-plugins/main/rules/China.lsr) | DIRECT | [ChinaMax](https://rule.kelee.one/Loon/ChinaMax.lsr)、[LAN](https://kelee.one/Tool/Loon/Lsr/LAN_SPLITTER.lsr)、[CN REGION](https://kelee.one/Tool/Loon/Lsr/REGION_SPLITTER.lsr) |

## 更新与回退

AdRules 由 Loon 直接向 [Cats-Team](https://github.com/Cats-Team/AdRules) 更新，参见[来源清单](https://github.com/Cats-Team/AdRules/blob/script/Source.md)。其余组由 [同步脚本](sync.py) 按 [来源清单](sources.json) 生成。任一来源下载失败、格式异常、条数超出基准的 80% 至 130%，或旧规则保留率低于 85%，该组沿用上一个版本。切回原订阅时先恢复对应的原分组，再停用 WM 分组。

## 来源与署名

- 可莉 [ShuntRules](https://github.com/luestr/ShuntRules) 使用 [blackmatrix7 的 ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) 数据。局域网与地区规则来自可莉 [ProxyResource](https://github.com/luestr/ProxyResource)，相应内容按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 共享。
- 其余规则取自 sooyaaabo 的 Loon 规则源及秋风 [AWAvenue Ads Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule)。各来源保留原作者权利。此处保留分流条件，调整格式、合并相邻同策略的订阅并去重。
