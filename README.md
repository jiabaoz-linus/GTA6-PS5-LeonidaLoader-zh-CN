# LeonidaLoader 简体中文汉化

本仓库维护 GTA VI 修改器 LeonidaLoader 的简体中文菜单、武器、载具和地点译名。当前适配上游 **v0.3b1**，汉化修订号为 **r2**。构建时需要自行准备原作者发布的对应版本 ELF。

**原项目为 AlexZero 制作的 Leonida Mod Menu。** v0.3b1 在菜单中署名 `Made By AlexZero`，并内置 GoodFeelings 网址。后续原版更新可从以下入口跟进。[原项目主页（GoodFeelings）](https://goodfeelings.cc/) · [原作者 AlexZero](https://x.com/Alex0_SH) · [GoodFeelings Discord](https://discord.gg/xFGK9vnve6)

## 构建 v0.3b1-r2

下载或克隆本仓库，在仓库根目录使用 Python 3.9 或更高版本运行以下命令。脚本只使用 Python 标准库。两个参数依次为原版文件路径和汉化输出路径。

```powershell
python tools/build.py "LeonidaLoader_v0.3b1.elf" "LeonidaLoader_v0.3b1_zh-CN_r2.elf"
```

脚本先校验原版文件，再应用菜单补丁和词表，最后回读输出。当前发布基准的 SHA-256 如下。

| 文件 | SHA-256 |
| --- | --- |
| 上游 v0.3b1 | `f22af88fb5882584f5ec259a03a714b6c157e01d3f668cde7e0906b3561e9cb2` |
| 简体中文 v0.3b1-r2 | `c775110f1ea6e593ab362b927c1d5cc6a56ba008ddc7158ad8a917cf5b5668a6` |

本版已在文件层面核对 106 个武器和装备条目、41 个车型备用名称、1,550 个地点及 566 个收集与探索条目。另有 286 个车型沿用游戏名称索引。PS5 实机上的字形、菜单宽度和游戏语言回退效果仍待验证。

## 修改译名

| 文件 | 内容 |
| --- | --- |
| [weapons.json](catalog/weapons.json) | 武器分类、武器与装备 |
| [vehicles.json](catalog/vehicles.json) | 载具分类和车型备用名称 |
| [places.json](catalog/places.json) | 地名、店名、人名等可复用的名称 |
| [qualifiers.json](catalog/qualifiers.json) | 颜色、标志物和探索线索等地点附注 |
| [v0.3b1-menu.json](versions/v0.3b1-menu.json) | v0.3b1 专用基础菜单补丁 |

词表采用“英文原名 → 简体中文”格式。修订现有译名时，编辑对应的中文值后重新构建。多家分店可共用同一个地名词条；脚本会把地点与分店编号、距离等附注重新组合。

译名优先采用同一物品或地点在 GTA VI 简中游戏画面、Rockstar 简中资料中的写法。可核实的例子包括“霍克与立德摩根左轮手枪”和“萨拉中性沙龙”。其他条目包含社区用名和项目暂译。提交译名修订时，请附上英文原名、建议译名，以及对应游戏截图或出处。[Rockstar 简中商店](https://store.rockstargames.com/zh-CN/game/buy-gta-vi) · [Rockstar 英文商店](https://store.rockstargames.com/game/buy-gta-vi) · [GamesDB 社区武器词库](https://gamesdb.gg/gta-6/zh/weapons)

## 原作者发布新版本后如何跟进

1. **记录上游版本。** 保存原作者发布页、版本号和原版文件 SHA-256。在 PowerShell 中可用 `Get-FileHash -Algorithm SHA256 "新版原文件.elf"` 计算。即使版本号相同，也应分别记录哈希不同的构建。
2. **核对英文条目。** 将新版菜单、武器、车型、地点和附注与现有词表对照。原名和含义均相同的条目可复用；新增或改名的条目要核实对应对象。保留型号、分店编号、距离和格式占位符。
3. **新增该版本的构建适配。** 在 `versions/` 保存新版专用菜单补丁，在 `tools/build.py` 中按输入 SHA-256 选择适配版本。重新核对名称表位置、记录数、容量、地图分页和资源校验值。当前脚本里的这些值专属于 v0.3b1，仅替换输入哈希不足以适配新版。保留旧版构建入口，便于回归验证。
4. **验证并发布。** 分别用新旧原版文件构建，核对词条回读、坐标、顺序和输出哈希。在游戏中抽查长枪名、车型回退名、同名分店和带距离的探索提示。按“上游版本 + 汉化修订号”标记版本，在发布说明中列明原作者发布页、输入和输出哈希、新增译名、已实测内容及待验证项。
