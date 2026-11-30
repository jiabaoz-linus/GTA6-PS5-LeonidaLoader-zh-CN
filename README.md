# LeonidaLoader 简体中文汉化

本项目为 AlexZero 的 GTA VI 修改器 **Leonida Mod Menu** 提供简体中文菜单和译名。当前支持上游 **v0.3b1**，汉化修订号为 **r2**。原版菜单署名 `Made By AlexZero`，并内置 GoodFeelings 网址。[原项目主页](https://goodfeelings.cc/) · [原作者 AlexZero](https://x.com/Alex0_SH) · [GoodFeelings Discord](https://discord.gg/xFGK9vnve6)

## 构建

准备原作者发布的 v0.3b1 ELF，在仓库根目录用 Python 3.9 或更高版本运行以下命令。两个参数依次为原版文件和输出文件的路径。脚本仅使用 Python 标准库。

```powershell
python tools/build.py "LeonidaLoader_v0.3b1.elf" "LeonidaLoader_v0.3b1_zh-CN_r2.elf"
```

脚本校验输入文件，应用基础菜单补丁与词表，再回读输出。可用文末的 [SHA-256](#sha-256) 核对结果。当前已在文件层面验证 106 个武器与装备条目、41 个车型备用名称、1,550 个地点和 566 个收集与探索条目。另有 286 个车型沿用游戏自身的名称索引。PS5 实机的中文字形、菜单宽度和备用名称显示仍待验证。

## 修订译名

在[文件索引](#文件索引)中找到相应词表，按英文原名修改中文值，再重新构建。多个分店共用同一名称时，只需修改一次；构建时会重新组合分店编号、距离等附注。

优先使用 GTA VI 简中游戏画面或 Rockstar 简中资料中可核实的名称，例如“霍克与立德摩根左轮手枪”和“萨拉中性沙龙”。其他条目含社区译名和项目暂译。提交修订时请附英文原名、建议译名和截图或出处。代码注释、文档字符串和 Git 提交说明使用英文。[Rockstar 简中商店](https://store.rockstargames.com/zh-CN/game/buy-gta-vi) · [Rockstar 英文商店](https://store.rockstargames.com/game/buy-gta-vi) · [GamesDB 社区武器词库](https://gamesdb.gg/gta-6/zh/weapons)

## 原作者发布新版本后如何跟进

1. **记录版本。** 保存原作者发布页、版本号和原版 ELF 的 SHA-256。可用 `Get-FileHash -Algorithm SHA256 "upstream.elf"` 计算。同一版本号下哈希不同的文件应分别记录。
2. **比对词条。** 对照新版菜单、枪械、车型、地点和附注。英文名和含义一致时可复用译名；新增或改名条目需核对对应对象。保留型号、编号、距离和格式占位符。
3. **适配构建。** 在 `versions/` 添加新版专用菜单补丁，在 `tools/build.py` 中按输入哈希选择适配版本。重新核对名称表位置、记录数、文本容量、地图分页和资源校验值。保留旧版构建入口，以便回归测试。
4. **验证与发布。** 分别构建新旧原版，回读译名、坐标、顺序和输出哈希。实机抽查长名称、车型备用名、同名分店和带距离的地点。在发布说明中写明上游版本与链接、汉化修订号、输入和输出哈希、译名变动及实测范围。

## 文件索引

| 文件 | 用途 |
| --- | --- |
| [weapons.json](catalog/weapons.json) | 武器分类、武器与装备 |
| [vehicles.json](catalog/vehicles.json) | 载具分类和车型备用名称 |
| [places.json](catalog/places.json) | 可复用的地名、店名和人名 |
| [qualifiers.json](catalog/qualifiers.json) | 颜色、标志物和探索线索 |
| [v0.3b1-menu.json](versions/v0.3b1-menu.json) | v0.3b1 基础菜单补丁 |
| [build.py](tools/build.py) | 离线构建脚本 |

## SHA-256

| 文件 | SHA-256 |
| --- | --- |
| 原版 v0.3b1 | `f22af88fb5882584f5ec259a03a714b6c157e01d3f668cde7e0906b3561e9cb2` |
| 简体中文版 v0.3b1-r2 | `c775110f1ea6e593ab362b927c1d5cc6a56ba008ddc7158ad8a917cf5b5668a6` |
