# GTA VI｜Leonida 菜单简体中文版（PS5）

这是 AlexZero 的 Leonida Mod Menu 简体中文汉化补丁，适用于 **v0.3b1**。菜单里的武器、载具、地点和探索提示都做了中文处理。原版和作者动态请看 [GoodFeelings 原项目主页](https://goodfeelings.cc/)、[AlexZero](https://x.com/Alex0_SH) 或 [项目 Discord](https://discord.gg/xFGK9vnve6)。

## 生成汉化版 ELF

当前分支生成 **r3-test 字体测试版**。从[发布页](https://github.com/jiabaoz-linus/GTA6-PS5-LeonidaLoader-zh-CN/releases)下载对应版本的 `Source code (zip)` 并解压。把原版 `LeonidaLoader_v0.3b1.elf` 放到 `README.md` 旁边，在这个目录打开终端，用 Python 3.9 或更高版本运行：

```powershell
python tools/build.py "LeonidaLoader_v0.3b1.elf" "LeonidaLoader_v0.3b1_zh-CN_r3-test.elf"
```

脚本只用 Python 标准库，运行成功后会打印生成文件的 SHA-256。文末有原版和两个汉化版本的校验值。要生成旧版，请使用 [r2 发布页](https://github.com/jiabaoz-linus/GTA6-PS5-LeonidaLoader-zh-CN/releases/tag/v0.3b1-r2)里的脚本。

### 菜单里的中文显示成方块

有玩家在 r2 上遇到过这种情况：左侧的「已载入」提示能显示中文，右侧菜单里的汉字却全是方块。r3-test 调整了右侧菜单的字体设置，让游戏为菜单文本框选用默认字体。这个版本还在等 PS5 实机验证。

测试时先看主菜单，再打开武器或地点列表，检查汉字和左侧图标是否都能显示。反馈时请注明游戏的显示语言，并附一张菜单截图。

## 补丁兼容性和菜单按键

**使用 Leonida 时，请关掉 GTA VI 的 60 FPS 补丁、VI-Patch，以及通过 PS Patch System 或其他载荷加载的游戏补丁。** 它们会改动相同的游戏代码，一起用可能导致游戏崩溃，或是菜单能打开、选项却不起作用。

在游戏中，同时按 **R3（按下右摇杆）+ 十字键右** 打开菜单。

## 译名和纠错

枪名、车名和地名优先沿用 GTA VI 的官方简中写法，比如“霍克与立德摩根左轮手枪”和“萨拉中性沙龙”。暂时查不到官方名称的条目用了社区译名或暂译。发现和游戏里写法不同的地方，欢迎[提个 Issue](https://github.com/jiabaoz-linus/GTA6-PS5-LeonidaLoader-zh-CN/issues)，带上英文原名、建议译名和游戏截图，方便对照。[Rockstar 简中商店](https://store.rockstargames.com/zh-CN/game/buy-gta-vi) · [英文原文](https://store.rockstargames.com/game/buy-gta-vi) · [GamesDB 社区武器词库](https://gamesdb.gg/gta-6/zh/weapons)

想自己改译名，找到对应的英文键，改右边的中文值，再运行一次构建命令就行。

| 要改的内容 | 词表 |
| --- | --- |
| 武器分类、枪械和装备 | [weapons.json](catalog/weapons.json) |
| 载具分类、车型备用名 | [vehicles.json](catalog/vehicles.json) |
| 地名、店名和人名 | [places.json](catalog/places.json) |
| 颜色、标志物和探索提示 | [qualifiers.json](catalog/qualifiers.json) |

同一家店的多处分店可以共用一个词条，分店编号和距离由脚本拼回去。r2 已逐条回读 106 个武器与装备条目、41 个车型备用名、1,550 个地点和 566 个收集与探索条目。另有 286 个车型直接读取游戏内名称。中文字形、长名称是否截断，以及车型备用名的显示效果，还需要在 PS5 上实测。

## 跟进原版更新

拿到新版 ELF 后，先记下原作者的发布链接、版本号和 SHA-256。同一版本号也可能有不同构建，以文件哈希区分。对照新版英文条目时，同名且含义一致的可以沿用旧译；新增或改名的单独核对，保留型号、编号、距离和格式占位符。

每个上游版本都需要单独适配菜单补丁。现有的 [v0.3b1 菜单补丁](versions/v0.3b1-menu.json) 和[构建脚本](tools/build.py)用的是这一版的名称表位置、条目数和可用空间。适配新版时，还要核对地图分页和资源校验值，再让脚本按输入哈希选择对应版本。

发布前分别构建新旧两版，核对输出哈希、地点坐标和条目顺序。有实机时，重点看长枪名、车型备用名、同名分店和带距离的地点。发布说明里写清楚对应的原版、汉化修订号、改过的译名和实测情况。代码注释、文档字符串和 Git 提交说明使用英文。

## 文件校验

在 PowerShell 中运行 `Get-FileHash -Algorithm SHA256 "文件名.elf"`，即可与下表对照。

| 文件 | SHA-256 |
| --- | --- |
| 原版 v0.3b1 | `f22af88fb5882584f5ec259a03a714b6c157e01d3f668cde7e0906b3561e9cb2` |
| 简体中文版 v0.3b1-r2 | `c775110f1ea6e593ab362b927c1d5cc6a56ba008ddc7158ad8a917cf5b5668a6` |
| 中文字体测试版 v0.3b1-r3-test | `69774a7a88852ebb8ebbac8829de8a3913ab508e01c1d99782f5639654cf34ae` |
