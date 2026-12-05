# 无畏契约设置完整清单 v4（国服 / 中文客户端）

- 生成日期：2026-12-05
- 基线版本：PC 端 Patch 11.06（2025-09）至 Patch 13.06 / 13.08 / 13.10
- 来源：三份分项调研交叉核对（`research-controls.md`、`research-crosshair-video-audio.md`、`research-general-ui.md`）+ 我本人逐项复核
- **共计 234 项**（通用 32、控制 69、准星 46、视频 39、音频 28、观战 20）
- v3.1 只有 84 项，**v4 新增 150 项**，另改正 v3.1 的 8 处硬错误（见文末对照表）
- 2026-12-05 第二轮调研修正：**删除 V16**（与 G02“敌军显示颜色”同项，游戏内只有通用→辅助功能一处）；**删除 A22**（Riot 官方 2026-05-25 语音排障指南：团队语音仅按键说话，无“团队语音激活模式”此项）；**G32 补第三档**（网络缓冲实为三档：最低/适中/最高）；**V25 补 16x**（各向异性过滤确有 16x 档，Off 档存疑不收录）；**V40 确认为独立项**（与 V36 不同，见附录）
- 状态说明：
  - **已核实**：中文名有中文来源逐字佐证（游民星空职业选手设置页、虎扑等），或我本人用第二来源复核一致；**“已核实（实拍）”表示以游戏内实拍截图逐字确认为准**
  - **待核实**：英文原名/分区/顺序已核实，中文名暂无逐字对应的国服游戏内文字（直译或单来源），须以国服客户端实机截图逐项打勾；v4 代码里照常收录（识别不到就保持“未知”，绝不写默认值），不影响使用
  - **存疑未收录**：见文末，不编入代码
- 顶层标签页顺序（游戏内实际顺序）：通用 → 控制 → 准星 → 视频 → 音频 → 观战
- 类型：key=键位 / slider=滑杆或数字输入 / toggle=开关 / choice=下拉多选 / action=按钮入口（识别跳过）/ mirror=镜像集合

> 我本人复核结论（2026-12-05 补充核查）：
> - 准星“轮廓 / 内线 / 外线”已定：游民星空 5 名以上职业选手设置页一致写作“轮廓 / 轮廓不透明度 / 轮廓厚度 / 显示内线 / 显示外线”，“外框 / 内侧线 / 外侧线”写法未见采用，不采信。
> - 通用“敌军显示颜色 / 让玩家保持在小地图中心 / 对我方队伍以外的玩家隐藏名称 / 自动拒绝好友邀请 / 第一人称惯用手”已定：虎扑设置介绍逐字佐证。
> - 控制“房间语音 U / 队伍语音 V”已定：英文多源一致 U=Party、V=Team；v3.1 的 Y/左 Alt 是用户个人改键，不是默认。
>
> **游戏内实拍逐字核对（2026-12-05，`test-shots/`，虎扑 2023-06-14 国服实拍 2 张 + Dignitas 英文实拍 5 张）——以下中文名以截图为准，已改表：**
> - “机瞄灵敏度倍数”不是“ADS 灵敏度倍数”；“开镜灵敏度倍数”是狙击镜倍率。两行都在通用→鼠标，值均为 1。
> - 地图区实拍文字：旋转（选项 旋转/固定）、固定方位（选项 保持一致/基于面向）、保持玩家居中、小地图尺寸 1.1、小地图缩放 0.9、小地图视野范围、显示地图区域名称（选项 总是）。
> - 隐私区实拍文字：对房间外的玩家隐藏我的名称、房间以外的玩家使用英雄名称、自动拒绝好友请求、仅允许好友发送组队邀请。
> - 旧版原始输入缓冲在国服显示为“[测试]原始输入缓冲”，现已删除。
> - 视频页实拍顺序：分辨率 → 显示模式 → 显示器 → 拉伸模式 → [应用/还原] → 限制帧率（使用电池时）→ 菜单中 → 后台 → 始终；最大帧率值带一位小数（60.0 / 144.0 / 30.0）。
> - 准星页实拍：顶部为准星实时预览图；通用区顺序：颜色 → 轮廓 → 轮廓不透明度 → 轮廓粗细 → 中心点 → 中心点不透明度 → 中心点粗细 → 开火错误淡出准星。
> - 2023 年国服截图顶层标签有“比赛”（最左）；2025 年后英文实拍未见“比赛”标签，当前版本是否存在待实机确认，v4 暂不收录比赛页。

---

## 一、通用（General）— 32 项

分区顺序：辅助功能 → 鼠标 → 地图 → 隐私 → 用户界面 → 内容过滤 → 网络

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| G01 | 辅助功能 | 文本语言 | Text Language | choice | 待核实 |
| G02 | 辅助功能 | 敌军显示颜色 | Enemy Highlight Color | choice | 已核实 |
| G03 | 鼠标 | 瞄准灵敏度 | Sensitivity: Aim | slider | 待核实 |
| G04 | 鼠标 | 开镜灵敏度倍率 | Scoped Sensitivity Multiplier | slider | 待核实 |
| G05 | 鼠标 | 机瞄灵敏度倍数 | ADS Sensitivity Multiplier | slider | 已核实（实拍） |
| G06 | 鼠标 | 反转鼠标 | Invert Mouse | toggle | 待核实 |
| G07 | 地图 | 旋转 | Rotate | choice | 已核实（实拍，选项：旋转/固定） |
| G08 | 地图 | 固定方位 | Fixed Orientation | choice | 已核实（实拍，选项：保持一致/基于面向） |
| G09 | 地图 | 小地图尺寸 | Minimap Size | slider | 已核实 |
| G10 | 地图 | 小地图缩放 | Minimap Zoom | slider | 已核实 |
| G11 | 地图 | 保持玩家居中 | Keep Player Centered | toggle | 已核实（实拍） |
| G12 | 地图 | 小地图视野范围 | Minimap Vision Cones | toggle | 已核实 |
| G13 | 地图 | 显示地图区域名称 | Show Map Region Names | choice | 已核实（实拍，选项含“总是”） |
| G14 | 隐私 | 对房间外的玩家隐藏我的名称 | Hide My Riot ID from Players Outside My Party | toggle | 已核实（实拍） |
| G15 | 隐私 | 房间以外的玩家使用英雄名称 | Use Generic Names for Players Outside My Party | toggle | 已核实（实拍） |
| G16 | 隐私 | 自动拒绝好友请求 | Auto-Reject Friend Requests | toggle | 已核实（实拍） |
| G17 | 隐私 | 仅允许好友发送组队邀请 | Only Allow In-Game Party Requests from Friends | toggle | 已核实（实拍） |
| G18 | 用户界面 | 显示新手玩家提示 | Show New Player Tips | toggle | 待核实 |
| G19 | 用户界面 | 第一人称惯用手 | First Person Handedness | choice | 部分核实（选项：左手/右手；控件形态待核实） |
| G20 | 用户界面 | 在游戏中隐藏用户界面 | Hide User Interface In Game | toggle | 待核实 |
| G21 | 用户界面 | 始终显示物品栏 | Always Show Inventory | toggle | 待核实 |
| G22 | 用户界面 | 始终显示玩家装备 | Player Loadouts Always Visible | toggle | 待核实 |
| G23 | 用户界面 | 切换至上一/下一武器时循环物品栏 | Cycle to Next/Prev Weapon Wraps Inventory | toggle | 待核实（分区冲突：英文实拍在通用→鼠标区，国服位置待实机确认） |
| G24 | 用户界面 | 切换武器时包含爆能器 | Cycle to Next/Prev Weapon Includes Spike | toggle | 待核实 |
| G25 | 用户界面 | 不稳定状态指示器 | Instability Indicators | toggle | 待核实 |
| G26 | 用户界面 | 显示弹道 | Show Bullet Tracers | toggle | 待核实 |
| G27 | 用户界面 | 显示观战者数量 | Show Spectator Count | toggle | 待核实 |
| G28 | 用户界面 | 隐藏轮廓和菲涅尔效果 | Hide Outlines and Fresnel | toggle | 待核实 |
| G29 | 内容过滤 | 显示成熟内容 | Show Mature Content | toggle | 待核实（国服可能缺失） |
| G30 | 内容过滤 | 显示尸体 | Show Corpses | toggle | 待核实（国服表现可能不同） |
| G31 | 内容过滤 | 显示血液 | Show Blood | toggle | 待核实 |
| G32 | 网络 | 网络缓冲 | Network Buffering | choice | 部分核实（三档已核实：最低/适中/最高；中间档中文名“适中”待核实） |

> 已删除（不要做进 v4）：原始输入缓冲（Raw Input Buffer），Patch 11.06 起永久开启、不可配置。

---

## 二、控制（Controls）— 69 项

子标签顺序：操作 → 装备 → 沟通 → 界面

### 操作（Actions）

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| K01 | 技能 | 使用/装备技能 1 | Use/Equip Ability: 1 | key | 已核实 |
| K02 | 技能 | 使用/装备技能 2 | Use/Equip Ability: 2 | key | 已核实 |
| K03 | 技能 | 使用/装备技能 3 | Use/Equip Ability: 3 | key | 已核实 |
| K04 | 技能 | 使用/装备技能：终极技能 | Use/Equip Ability: Ultimate | key | 已核实 |
| K05 | 移动 | 前进 | Forward | key | 已核实 |
| K06 | 移动 | 后退 | Back | key | 已核实 |
| K07 | 移动 | 向左平移 | Strafe Left | key | 已核实 |
| K08 | 移动 | 向右平移 | Strafe Right | key | 已核实 |
| K09 | 移动 | 默认移动模式 | Default Movement Mode | choice | 部分核实（双段按钮，英文 Walk/Run 实拍；中文名“跑/步行”待核实） |
| K10 | 移动 | 步行 | Walk | key | 已核实 |
| K11 | 移动 | 切换步行 | Toggle Walk | toggle | 待核实 |
| K12 | 移动 | 跳跃 | Jump | key | 已核实 |
| K13 | 移动 | 蹲伏 | Crouch | key | 已核实 |
| K14 | 移动 | 切换蹲伏 | Toggle Crouch | toggle | 待核实 |
| K15 | 移动 | 向上飞 | Fly Up | key | 已核实 |
| K16 | 移动 | 向下飞 | Fly Down | key | 已核实 |
| K17 | 自定义游戏移动 | 切换作弊：幽灵 | Toggle Cheat: Ghost | key | 待核实 |

### 装备（Equipment）

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| K18 | 武器 | 射击 | Fire | key | 已核实 |
| K19 | 武器 | 辅助射击 | Alternate Fire | key | 已核实 |
| K20 | 武器 | 瞄准 | Aim Down Sights | choice | 待核实 |
| K21 | 武器 | 狙击枪瞄准 | Sniper Rifle Aim | choice | 部分核实（选项“长按使用/开关模式”有中文来源，待实机截图最终确认；选“长按使用”时 K22/K23 禁用） |
| K22 | 武器 | 切换瞄准镜倍率 | Operator Zoom | choice | 部分核实（选项“循环/切换”，中文名与形态待核实；仅当 K21=开关模式时可用） |
| K23 | 武器 | 按住切换瞄准镜倍率 | Operator Zoom (Hold) | choice | 待核实（整项单来源；仅当 K22=切换时解锁） |
| K24 | 武器 | 自动重新进入瞄准镜 | Auto Re-enter Scope | toggle | 待核实 |
| K25 | 武器 | 换弹 | Reload | key | 已核实 |
| K26 | 装备 | 装备主要武器 | Equip Primary Weapon | key | 已核实 |
| K27 | 装备 | 装备次要武器 | Equip Secondary Weapon | key | 已核实 |
| K28 | 装备 | 装备近战武器 | Equip Melee Weapon | key | 已核实 |
| K29 | 装备 | 装备爆能器 | Equip Spike | key | 待核实 |
| K30 | 装备 | 切换至下一件武器 | Cycle to Next Weapon | key | 待核实 |
| K31 | 装备 | 切换至上一件武器 | Cycle to Previous Weapon | key | 待核实 |
| K32 | 装备 | 装备最近使用武器 | Equip Last Used Item | key | 待核实 |
| K33 | 装备 | 丢弃装备的物品 | Drop Equipped Item | key | 已核实 |
| K34 | 装备 | 自动装备优先级 | Auto-Equip Prioritizes | choice | 部分核实（选项“最强/最近装备”；第二档单来源，中文名待核实） |
| K35 | 互动 | 查看 | Inspect | key | 待核实（“查看”与“检视武器”两说） |
| K36 | 互动 | 使用物件 | Use Object | key | 待核实（“使用物件”与“使用物品”两说） |
| K37 | 互动 | 使用爆能器（安放或拆除） | Use Spike (Plant or Defuse) | key | 待核实 |
| K38 | 互动 | 使用物品（轻按）/打开表情轮盘（按住） | Use Item (Tap) / Open Expression Wheel (Hold) | key | 待核实 |
| K39 | 互动 | 表情轮盘按住打开 | Expression Wheel Open on Hold | toggle | 待核实 |

### 沟通（Communication）

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| K40 | 沟通 | 房间语音按住发言键 | Party Voice Push to Talk | key | 待核实 |
| K41 | 沟通 | 队伍语音按住发言键 | Team Voice Push to Talk | key | 待核实 |
| K42 | 沟通 | 信号（点击）/信号轮盘（长按） | Ping (Tap) / Ping Wheel (Hold) | key | 待核实（“信号”与“标记”两说） |
| K43 | 沟通 | 无线电指令菜单索引 | Radio Command Menu Index | key | 待核实 |
| K44 | 沟通 | 无线电指令轮盘索引 | Radio Command Wheel Index | key | 待核实 |
| K45 | 沟通 | 打开队伍聊天 | Open Team Chat | key | 待核实 |
| K46 | 沟通 | 打开小队聊天 | Open Party Chat | key | 待核实 |
| K47 | 沟通 | 打开全体聊天 | Open All Chat | key | 待核实 |
| K48 | 沟通 | 信号轮盘按住延迟 | Ping Wheel Hold Delay | slider | 待核实 |

### 界面（Interface）

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| K49 | 界面 | 显示队友装备（按住） | Show Teammate Loadouts (Hold) | key | 待核实 |
| K50 | 界面 | 战斗记录 | Combat Report | key | 已核实 |
| K51 | 界面 | 技能描述提示 | Agent Ability Tooltip | key | 已核实 |
| K52 | 界面 | 打开军械库（按住） | Open Armory | key | 已核实 |
| K53 | 界面 | 打开地图（切换） | Open Map (Toggle) | key | 已核实 |
| K54 | 界面 | 打开地图（按住） | Open Map (Hold) | key | 待核实 |
| K55 | 界面 | 显示计分板（按住） | Show Scoreboard (Hold) | key | 已核实 |
| K56 | 界面 | 切换鼠标光标 | Toggle Mouse Cursor | key | 待核实 |
| K57 | 界面 | 投票选项 1 | Vote Option 1 | key | 待核实 |
| K58 | 界面 | 投票选项 2 | Vote Option 2 | key | 待核实 |
| K59 | 观战者 | 观战者：切换自由视角 | Observer: Toggle Free Camera | key | 待核实 |
| K60 | 观战者 | 观战者：观战玩家 1 | Observer: Observe Player 1 | key | 待核实 |
| K61 | 观战者 | 观战者：观战玩家 2 | Observer: Observe Player 2 | key | 待核实 |
| K62 | 观战者 | 观战者：观战玩家 3 | Observer: Observe Player 3 | key | 待核实 |
| K63 | 观战者 | 观战者：观战玩家 4 | Observer: Observe Player 4 | key | 待核实 |
| K64 | 观战者 | 观战者：观战玩家 5 | Observer: Observe Player 5 | key | 待核实 |
| K65 | 观战者 | 观战者：观战玩家 6 | Observer: Observe Player 6 | key | 待核实 |
| K66 | 观战者 | 观战者：观战玩家 7 | Observer: Observe Player 7 | key | 待核实 |
| K67 | 观战者 | 观战者：观战玩家 8 | Observer: Observe Player 8 | key | 待核实 |
| K68 | 观战者 | 观战者：观战玩家 9 | Observer: Observe Player 9 | key | 待核实 |
| K69 | 观战者 | 观战者：观战玩家 10 | Observer: Observe Player 10 | key | 待核实 |

---

## 三、准星（Crosshair）— 46 项

子区顺序：准星配置文件 → 通用 → 主准星 → 瞄准（ADS）→ 狙击镜

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| C01 | 准星配置文件 | 准星配置文件 | Crosshair Profile | choice | 待核实（上限 15 个） |
| C02 | 准星配置文件 | 导入配置文件代码 | Import Profile Code | action | 已核实 |
| C03 | 准星配置文件 | 导出 / 复制配置文件代码 | Export Profile Code | action | 已核实 |
| C04 | 准星配置文件 | 删除配置文件 | Delete Profile | action | 待核实 |
| C05 | 通用 | 使用高级选项 | Use Advanced Options | toggle | 已核实 |
| C06 | 通用 | 显示观战准星 | Show Spectated Player's Crosshair | toggle | 已核实 |
| C07 | 通用 | 开火错误淡出准星 | Fade Crosshair With Firing Error | toggle | 已核实 |
| C08 | 通用 | 覆盖所有主准星 | Override All Primary Crosshairs With My Primary Crosshair | toggle | 已核实 |
| C09 | 通用 | 复制主准星（瞄准时） | Copy Primary Crosshair | toggle | 已核实 |
| C10 | 主准星 | 颜色 | Crosshair Color | choice | 已核实 |
| C11 | 主准星 | 自定义颜色 | Custom Color | slider（HEX 输入） | 已核实 |
| C12 | 主准星 | 轮廓 | Outlines | toggle | 已核实 |
| C13 | 主准星 | 轮廓不透明度 | Outline Opacity | slider | 已核实 |
| C14 | 主准星 | 轮廓粗细 | Outline Thickness | slider | 已核实 |
| C15 | 主准星 | 中心点 | Center Dot | toggle | 已核实 |
| C16 | 主准星 | 中心点不透明度 | Center Dot Opacity | slider | 已核实 |
| C17 | 主准星 | 中心点粗细 | Center Dot Thickness | slider | 已核实 |
| C18 | 主准星 | 覆盖射击偏差偏移 | Override Firing Error Offset With Crosshair Offset | toggle | 已核实 |
| C19 | 主准星 / 内线 | 显示内线 | Show Inner Lines | toggle | 已核实 |
| C20 | 主准星 / 内线 | 内线不透明度 | Inner Line Opacity | slider | 已核实 |
| C21 | 主准星 / 内线 | 内线长度 | Inner Line Length | slider | 已核实 |
| C22 | 主准星 / 内线 | 内线垂直长度 | Inner Line Vertical Length | slider | 已核实 |
| C23 | 主准星 / 内线 | 内线长度联动（链条图标，无文字） | Inner Line Length Link | toggle | 待核实（无文字标签，按图标定位） |
| C24 | 主准星 / 内线 | 内线粗细 | Inner Line Thickness | slider | 已核实 |
| C25 | 主准星 / 内线 | 内线偏移 | Inner Line Offset | slider | 已核实 |
| C26 | 主准星 / 内线 | 内线移动误差 | Inner Line Movement Error | toggle | 已核实 |
| C27 | 主准星 / 内线 | 内线移动误差倍数 | Inner Line Movement Error Multiplier | slider | 已核实 |
| C28 | 主准星 / 内线 | 内线射击误差 | Inner Line Firing Error | toggle | 已核实 |
| C29 | 主准星 / 内线 | 内线射击误差倍数 | Inner Line Firing Error Multiplier | slider | 已核实 |
| C30 | 主准星 / 外线 | 显示外线 | Show Outer Lines | toggle | 已核实 |
| C31 | 主准星 / 外线 | 外线不透明度 | Outer Line Opacity | slider | 已核实 |
| C32 | 主准星 / 外线 | 外线长度 | Outer Line Length | slider | 已核实 |
| C33 | 主准星 / 外线 | 外线垂直长度 | Outer Line Vertical Length | slider | 已核实（上限 10 还是 20 待核实） |
| C34 | 主准星 / 外线 | 外线长度联动（链条图标，无文字） | Outer Line Length Link | toggle | 待核实（无文字标签，按图标定位） |
| C35 | 主准星 / 外线 | 外线粗细 | Outer Line Thickness | slider | 已核实 |
| C36 | 主准星 / 外线 | 外线偏移 | Outer Line Offset | slider | 已核实 |
| C37 | 主准星 / 外线 | 外线移动误差 | Outer Line Movement Error | toggle | 已核实 |
| C38 | 主准星 / 外线 | 外线移动误差倍数 | Outer Line Movement Error Multiplier | slider | 已核实 |
| C39 | 主准星 / 外线 | 外线射击误差 | Outer Line Firing Error | toggle | 已核实 |
| C40 | 主准星 / 外线 | 外线射击误差倍数 | Outer Line Firing Error Multiplier | slider | 已核实 |
| C41 | 瞄准（ADS） | 瞄准准星（镜像集合） | Aim Down Sights Crosshair | mirror | 已核实（与主准星 C10–C40 完全相同的子项集合；仅在“使用高级选项”开且“复制主准星”关后可独立设置） |
| C42 | 狙击镜 | 狙击镜中心点 | Sniper Scope Center Dot | toggle | 已核实 |
| C43 | 狙击镜 | 狙击镜中心点颜色 | Sniper Scope Center Dot Color | choice | 已核实 |
| C44 | 狙击镜 | 狙击镜中心点自定义颜色 | Sniper Scope Center Dot Custom Color | slider（HEX 输入） | 已核实 |
| C45 | 狙击镜 | 狙击镜中心点粗细 | Sniper Scope Center Dot Thickness | slider | 已核实 |
| C46 | 狙击镜 | 狙击镜中心点不透明度 | Sniper Scope Center Dot Opacity | slider | 已核实 |

> 准星代码键（livecounts 实测 174 条职业代码验证）与游戏内项一一对应，共 43 个键，是读写准星配置最可靠的锚点；但代码键本身不是游戏内显示文字，UI 清单仍以本表为准。

---

## 四、视频 / 画面（Video）— 40 项

子区顺序：常规 → 图形质量 → 统计

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| V01 | 常规 | 显示模式 | Display Mode | choice | 部分核实（选项：全屏模式/全屏窗口模式/窗口模式；“窗口模式”中文名待核实） |
| V02 | 常规 | 分辨率 | Resolution | choice | 已核实 |
| V03 | 常规 | 显示器 | Monitor | choice | 待核实（“显示器”还是“监视器”） |
| V04 | 常规 | 宽高比 | Aspect Ratio | choice | 已核实 |
| V05 | 常规 | 拉伸模式 | Aspect Ratio Method | choice | 已核实（双段按钮，实拍；选项：填充/信箱模式） |
| V06 | 常规 | 限制帧率（使用电池时） | Limit FPS on Battery | toggle | 已核实（实拍顺序） |
| V07 | 常规 | 使用电池时最大帧率 | Max FPS on Battery | slider | 已核实（实拍，值带一位小数） |
| V08 | 常规 | 限制帧率（菜单中） | Limit FPS in Menus | toggle | 已核实（实拍顺序） |
| V09 | 常规 | 菜单中最大帧率 | Max FPS in Menus | slider | 已核实（实拍，值带一位小数） |
| V10 | 常规 | 限制帧率（后台） | Limit FPS in Background | toggle | 已核实（实拍顺序） |
| V11 | 常规 | 后台最大帧率 | Max FPS in Background | slider | 已核实（实拍，值带一位小数） |
| V12 | 常规 | 限制帧率（始终） | Limit FPS Always | toggle | 已核实（实拍顺序） |
| V13 | 常规 | 始终最大帧率 | Max FPS Always | slider | 已核实（实拍，值带一位小数） |
| V14 | 常规 | NVIDIA Reflex 低延迟 | NVIDIA Reflex Low Latency | choice | 待核实 |
| V15 | 常规 | AMD Anti-Lag 2 | AMD Anti-Lag 2 | toggle | 待核实（国服中文名未确认） |
| V17 | 图形质量 | 多线程渲染 | Multithreaded Rendering | toggle | 已核实 |
| V18 | 图形质量 | 材质质量 | Material Quality | choice | 已核实 |
| V19 | 图形质量 | 纹理质量 | Texture Quality | choice | 已核实 |
| V20 | 图形质量 | 细节质量 | Detail Quality | choice | 已核实 |
| V21 | 图形质量 | 界面质量 | UI Quality | choice | 已核实 |
| V22 | 图形质量 | 渐晕 | Vignette | toggle | 已核实 |
| V23 | 图形质量 | 垂直同步 | V-Sync | toggle | 已核实 |
| V24 | 图形质量 | 抗锯齿 | Anti-Aliasing | choice | 已核实 |
| V25 | 图形质量 | 各向异性过滤 | Anisotropic Filtering | choice | 已核实（5 档：1x/2x/4x/8x/16x；Off 档存疑不收录） |
| V26 | 图形质量 | 提高清晰度 | Improve Clarity | toggle | 已核实 |
| V27 | 图形质量 | 实验性锐化 | Experimental Sharpening | toggle | 已核实 |
| V28 | 图形质量 | 泛光 | Bloom | toggle | 已核实 |
| V29 | 图形质量 | 失真 | Distortion | toggle | 已核实 |
| V30 | 图形质量 | 投射阴影 | Cast Shadows | toggle | 待核实（“投射阴影”还是“第一人称阴影”） |
| V31 | 统计 | 客户端 FPS | Client FPS | choice | 已核实 |
| V32 | 统计 | 服务器 tick 率 | Server Tick Rate | choice | 已核实 |
| V33 | 统计 | 总帧时间 | Total Frame Time | choice | 已核实 |
| V34 | 统计 | CPU 帧时间 | CPU Frame Time | choice | 已核实 |
| V35 | 统计 | GPU 帧时间 | GPU Frame Time | choice | 已核实 |
| V36 | 统计 | 网络往返时间 | Network RTT | choice | 已核实 |
| V37 | 统计 | 网络往返时间 + 处理延迟 | Network RTT + Processing Delays | choice | 已核实 |
| V38 | 统计 | 网络往返时间抖动 | Network RTT Jitter | choice | 已核实 |
| V39 | 统计 | 丢包 | Packet Loss | choice | 已核实 |
| V40 | 统计 | 网络往返时间平均值 / 最大值 | Network RTT Avg / Max | choice | 部分核实（存在已核实，是独立项，与 V36 不同；中文名待核实） |

---

## 五、音频（Audio）— 29 项

子区顺序：音效 → 语音聊天 → 语音播报

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| A01 | 音效 | 总音量（主音量） | Master Volume | slider | 已核实 |
| A02 | 音效 | 音效音量 | Sound Effects Volume | slider | 已核实 |
| A03 | 音效 | 旁白音量 | Voice-over Volume | slider | 待核实 |
| A04 | 音效 | 视频音量 | Video Volume | slider | 已核实 |
| A05 | 音效 | 全部音乐总音量 | All Music Master Volume | slider | 已核实（2026-12-05 自测修正：原误标为 toggle，实为音量滑杆） |
| A06 | 音效 | 菜单和大厅音乐音量 | Menu and Lobby Music Volume | slider | 已核实 |
| A07 | 音效 | 选角音乐音量 | Agent Select Music Volume | slider | 已核实 |
| A08 | 音效 | 语音通话降低音乐音量 | VOIP Ducks Music | toggle | 已核实 |
| A09 | 音效 | 窗口失去焦点时静音音乐 | Mute Music When Game Window Out Of Focus | toggle | 已核实 |
| A10 | 音效 | 扬声器配置 | Speaker Configuration | choice | 已核实 |
| A11 | 音效 | 启用 HRTF | Enable HRTF | toggle | 已核实 |
| A12 | 语音聊天 | 输出设备 | Output Device | choice | 已核实 |
| A13 | 语音聊天 | 输入设备 | Input Device | choice | 已核实 |
| A14 | 语音聊天 | 传入语音音量 | Incoming Volume | slider | 已核实 |
| A15 | 语音聊天 | 麦克风音量 | Mic Volume | slider | 已核实 |
| A16 | 语音聊天 | 回环测试 | Loopback Test | toggle | 已核实 |
| A17 | 语音聊天 | 麦克风灵敏度阈值 | Mic Sensitivity Threshold | slider | 已核实 |
| A18 | 语音聊天 | 队伍语音聊天 | Party Voice Chat | toggle | 已核实 |
| A19 | 语音聊天 | 自定义游戏中的队伍语音 | Party Voice During Custom Game | toggle | 已核实 |
| A20 | 语音聊天 | 队伍语音激活模式 | Party Voice Activation Mode | choice | 已核实 |
| A21 | 语音聊天 | 团队语音聊天 | Team Voice Chat | toggle | 已核实 |
| A23 | 语音聊天 | 编辑语音聊天按键绑定 | Edit Voice Chat Key Bindings | action | 已核实（跳转到“控制 > 沟通”） |
| A24 | 语音播报 | 游戏玩法 | Gameplay | toggle | 已核实 |
| A25 | 语音播报 | 特工闲聊 | Agent Flavor | toggle | 已核实 |
| A26 | 语音播报 | 战术播报 | Tactical Callout | toggle | 待核实 |
| A27 | 语音播报 | 表情 | Emotes | toggle | 待核实 |
| A28 | 语音播报 | 播报员 | Announcer | toggle | 已核实 |
| A29 | 语音播报 | 语音通话降低语音播报音量 | VOIP Ducks Flavor VO | toggle | 待核实 |

> 音频注意：没有独立的“脚步声音量 / 武器音量 / 环境音量”滑杆（均归入音效音量）；“全部音乐总音量”关掉后 A06/A07 失效（联动置灰）。

---

## 六、观战（Viewing）— 20 项

子区顺序：通用观战与回放 → 回放界面（仅回放）

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| S01 | 通用观战与回放 | 隐藏第一人称手臂（仅观战者） | Hide First Person Arms (Observers Only) | toggle | 待核实 |
| S02 | 通用观战与回放 | 观战者按队伍显示特工惯用手 | Observers See Agent Handedness Based on Team | toggle | 待核实 |
| S03 | 通用观战与回放 | 对观战者隐藏被观战特工头像 | Hide the Spectated Agent Portrait for Observers | toggle | 待核实 |
| S04 | 通用观战与回放 | 对观战者全屏显示致盲效果 | Show Full Screen Blind for Observers | toggle | 待核实 |
| S05 | 通用观战与回放 | 在小地图上显示玩家按键绑定 | Show Player Keybinds on Minimap | toggle | 待核实 |
| S06 | 通用观战与回放 | 在大地图上显示玩家按键绑定 | Show Player Keybinds on Megamap | toggle | 待核实 |
| S07 | 通用观战与回放 | 使用全屏不透明背景大地图 | Use Full Screen Megamap with Opaque Background | toggle | 待核实 |
| S08 | 通用观战与回放 | 准星颜色使用队伍颜色 | Use Team Color for Crosshair Color | toggle | 待核实 |
| S09 | 通用观战与回放 | 队伍颜色影响观战者 HUD | Team Colors Affect HUD for Observers | toggle | 待核实 |
| S10 | 通用观战与回放 | 观战自由镜头移动速度（快速） | Observer Free Camera Fast Speed | slider | 待核实 |
| S11 | 通用观战与回放 | 观战自由镜头移动速度（慢速） | Observer Free Camera Slow Speed | slider | 待核实 |
| S12 | 通用观战与回放 | 观战时按键切换计分板 | Observer Press To Toggle Scoreboard | toggle | 待核实 |
| S13 | 通用观战与回放 | 隐藏轮廓和菲涅尔效果 | Hide Outlines and Fresnel | toggle | 待核实 |
| S14 | 回放界面（仅回放） | 在比赛时间轴上显示击杀与死亡线 | Show Lines for Kills & Deaths on Match Timeline | toggle | 待核实 |
| S15 | 回放界面（仅回放） | 在比赛时间轴上以图标显示大招使用 | Show Icons for Ultimate Use on Match Timeline | toggle | 待核实 |
| S16 | 回放界面（仅回放） | 在比赛时间轴上显示书签图标 | Show Bookmark Icons on Match Timeline | toggle | 待核实 |
| S17 | 回放界面（仅回放） | 显示按钮快捷键 | Show Button Shortcuts | toggle | 待核实 |
| S18 | 回放界面（仅回放） | 观战已阵亡玩家 | Spectate Dead Players | toggle | 待核实 |
| S19 | 回放界面（仅回放） | 在计分板显示最终比赛数据 | Show Final Match Stats in Scoreboard | toggle | 待核实 |
| S20 | 回放界面（仅回放） | 回放中始终显示玩家装备 | Player Loadouts Always Visible In Replays | toggle | 待核实 |

> 观战页是 Patch 11.06（2025-09，国服 10-09）随回放系统新增的顶层标签页，老攻略只有前 5 个标签。v3.1 把它叫“查看”且只有 1 项，是错的。

---

## 七、存疑未收录（不编入 v4 代码）

| 说法 | 结论 |
|---|---|
| 不自动装备近战武器（Do Not Auto-Equip Melee） | 仅 setup.gg 一家提到，其余来源均无此行；疑似误写或新版本新增。暂不实现；若用户游戏内实际有此行，识别时会报“未识别行”，再补。 |
| 投票选项 3 / 投票选项 4（F7/F8） | 仅 v3.1 一家列出；投降/重开投票一般只有 F5 同意 / F6 拒绝，F7/F8 是否真实存在高度存疑。暂不实现。 |
| 原始输入缓冲（Raw Input Buffer） | Patch 11.06 起永久开启、不可配置，设置里已无此项。删除。 |
| 字幕 / 局外结算界面 / 计分板开关 / 击杀信息显示 / 伤害数字 / 血条显示 / 准星跟随 / 屏蔽 / 举报 | 设置菜单里没有这些独立开关，不要编。 |
| 视频页“击杀横幅”/“动态模糊”/“禁用准星” | 多源均未证实属于视频页/准星页，不要编。 |
| 音频“脚步声 / 武器 / 环境音量”独立滑杆 | 均归入音效音量，不要单立项。 |
| “特工”标签页 | 设置界面里没有，特工选择/合约在主客户端，不做。 |

---

## 八、v3.1 已知错误对照（v4 已改正）

| v3.1 的问题 | 正确情况 |
|---|---|
| 技能顺序 技能1=Q、技能2=E、技能3=C | 技能1=C、技能2=Q、技能3=E、终极=X |
| 蹲伏=左 Shift、步行=左 Ctrl（互换） | 蹲伏=左 Ctrl、步行=左 Shift |
| 装备主要武器=Q、查看=E、使用物品（按住）=F | 装备主要武器=1、查看=Y、使用物件=F；Q/E 是技能键 |
| “使用屠龙者”一行 | 无此项，实为“使用爆能器（安放或拆除）”=4 |
| 房间语音=Y、队伍语音=左 Alt | 默认应为房间语音=U、队伍语音=V（Y/左 Alt 是用户个人改键） |
| 准星“主要”子标签名 | 游戏内是“主准星”；另有“瞄准（ADS）”“狙击镜”两个子区 |
| 准星默认值多处错误（轮廓不透明度 1、中心点默认“开”、内线长度 3、内线偏移 2、外线不透明度 0.3） | v4 取消全部默认值，见审计文档 Bug 4 |
| “查看”标签页只有 1 项 | 实为“观战”标签页，20 项 |
| 缺失约 152 项 | 见本表全部 |

---

## 九、附录 A：下拉选项类设置项（2026-12-05 第二轮调研，`research-dropdown-options.md`）

### 控件分三种形态，绝不能一律按“点 ▼ 展开下拉”处理

| 形态 | 特征 | 实拍佐证 | 涉及项 |
|---|---|---|---|
| **A. 真下拉（▼）** | 关闭时行右侧显示当前值文字，最右侧一个 ▼ 箭头；点开后出现选项列表，当前选中项高亮 | dignitas-general：Text Language 显示 `English (United States)` + ▼；Enemy Highlight Color 显示 `Red (Default)` + ▼；Show Map Region Names 显示 `Always` + ▼；dignitas-video：Resolution / Display Mode / Monitor 均显示值 + ▼；dignitas-crosshair：Crosshair Color 显示 `Green` + ▼；hupu-1：显示地图区域名称 显示 `总是` + ▼ | G01、G02、G13、C01、C10、C43、V01、V02、V03、V04、V14、V18–V21、V24、V25、V31–V40、A10、A12、A13、A20（共 33 项） |
| **B. 双段分段按钮** | 两个选项并排各占一半行宽，当前选中项底色变亮高亮，另一项变暗；没有 ▼，没有展开列表 | hupu-1（国服实拍）：旋转行 `旋转 \| 固定`，旋转高亮；固定方位行 `保持一致 \| 基于面向`，基于面向高亮；dignitas-video：Aspect Ratio Method 行 `Letterbox \| Fill`，Letterbox 高亮；dignitas-controls：Default Movement Mode 行 `Walk \| Run`，Run 高亮 | G07、G08、K09、V05（4 项，全部实拍确认） |
| **C. 开关式双段按钮（On/Off）** | 与 B 同形，但选项固定为 开/关；清单里标为 toggle，不在 choice 项内，仅作对照 | hupu-1/hupu-2、dignitas 全页 | —— |

> **展开态待核实**：本次没有任何一张实拍截图拍到下拉框“展开后”的样子（选项列表、选中项高亮样式）。任务书所述“打开后选中项高亮”按常规 UI 规律采信，展开态的具体外观（列表位置、行高、选中项标记方式）须以国服客户端实拍补一张展开态截图为准。
>
> **关闭态显示方式（通用规律，实拍确认）**：真下拉行关闭时，右侧值区显示当前选项的完整文字（左对齐于值区），最右侧一个小的 ▼ 箭头；分段按钮行关闭时即为最终形态，选中项底色亮、未选中项底色暗，无 ▼。
>
> **识别与应用**：真下拉——先读关闭态当前值，再点开读全部选项 + 亮度采样定选中项交叉核对，最后点已选中项关闭（不改值）；应用时点开下拉、点目标选项、回读关闭态值确认。分段按钮——直接点目标选项所在的一半，再亮度采样 + 回读确认，绝不点开下拉。完整识别（点开全部下拉）与日常快速识别分模式，见审计文档速度一节。

### 全部 choice 项选项表（42 项有效；V16、A22 已删除，见第二节修正说明）

| # | 项（中文名） | 形态 | 选项（中文 / 英文，按游戏内顺序） | 状态 |
|---|---|---|---|---|
| G01 | 文本语言 | 真下拉 ▼ | 约 16 种语言，例 English (United States)；国服列表待实机 | 部分核实 |
| G02 | 敌军显示颜色 | 真下拉 ▼ | 红（默认）/ 黄（红色盲模式）/ 黄（绿色盲模式）/ 紫（蓝色盲模式） | 部分核实（后两项中文名、国服红色待核实） |
| G07 | 旋转 | 双段按钮 | 旋转 / 固定 | 已核实（实拍） |
| G08 | 固定方位 | 双段按钮 | 保持一致 / 基于面向 | 已核实（实拍） |
| G13 | 显示地图区域名称 | 真下拉 ▼ | 总是 / 从不 | 部分核实（“从不”中文名待核实） |
| G19 | 第一人称惯用手 | 真下拉 ▼（待确认） | 左手 / 右手 | 部分核实（控件形态待核实） |
| G32 | 网络缓冲 | 真下拉 ▼ | 最低 / 适中 / 最高 | 部分核实（中间档中文名待核实） |
| K09 | 默认移动模式 | 双段按钮 | 跑 / 步行 | 部分核实（中文名待核实） |
| K20 | 瞄准 | 双段按钮？ | 按住 / 切换 | 部分核实（中文名、形态待核实） |
| K21 | 狙击枪瞄准 | 双段按钮？ | 长按使用 / 开关模式 | 部分核实（中文名待实机最终确认） |
| K22 | 切换瞄准镜倍率 | 双段按钮？ | 循环 / 切换 | 部分核实（中文名、形态待核实） |
| K23 | 按住切换瞄准镜倍率 | 未知 | 未知（推测同 K22） | 待核实（整项单来源） |
| K34 | 自动装备优先级 | 双段按钮？ | 最强 / 最近装备 | 部分核实（第二档单来源、中文名待核实） |
| C01 | 准星配置文件 | 真下拉 ▼ | 动态列表（用户已保存档案名），上限 15 个 | 已核实（上限 15；按钮中文名待核实） |
| C10 | 颜色（准星） | 真下拉 ▼ | 白色 / 绿色 / 黄绿色 / 绿黄色 / 黄色 / 青色 / 粉色 / 红色 / 自定义 | 已核实（英文+代码键；中文全称待实机最终确认） |
| C43 | 狙击镜中心点颜色 | 真下拉 ▼ | 同 C10（默认红色） | 已核实（英文+代码键；中文全称待核实） |
| V01 | 显示模式 | 真下拉 ▼ | 全屏模式 / 全屏窗口模式 / 窗口模式 | 部分核实（“窗口模式”中文名待核实） |
| V02 | 分辨率 | 真下拉 ▼ | 动态（随显示器），如 1,920 x 1,080 16:9 (144Hz) | 已核实 |
| V03 | 显示器 | 真下拉 ▼ | 动态（已连接显示器），如 1. ACI24A4 (1920 x 1080 16:9) | 部分核实（项名中文待核实） |
| V04 | 宽高比 | 真下拉 ▼ | 动态：16:9 / 4:3 / 21:9 / 5:4 / 5:3 / 1:1… | 已核实 |
| V05 | 拉伸模式 | 双段按钮 | 填充 / 信箱模式 | 已核实（实拍+中文） |
| V14 | NVIDIA Reflex 低延迟 | 真下拉 ▼ | 关闭 / 开启 / 开启+加速 | 部分核实（中文名待核实；仅 N 卡显示） |
| V18 | 材质质量 | 真下拉 ▼ | 低 / 中 / 高 | 已核实 |
| V19 | 纹理质量 | 真下拉 ▼ | 低 / 中 / 高 | 已核实 |
| V20 | 细节质量 | 真下拉 ▼ | 低 / 中 / 高 | 已核实 |
| V21 | 界面质量 | 真下拉 ▼ | 低 / 中 / 高 | 已核实 |
| V24 | 抗锯齿 | 真下拉 ▼ | 无 / MSAA 2x / MSAA 4x | 已核实（无 MSAA 8x 档） |
| V25 | 各向异性过滤 | 真下拉 ▼ | 1x / 2x / 4x / 8x / 16x | 已核实（16x 存在；Off 档存疑不收录） |
| V31–V40 | 统计（10 项） | 真下拉 ▼ | 隐藏 / 仅文字 / 仅图表 / 两者都显示 | 部分核实（中文名待核实；V40 是独立项） |
| A10 | 扬声器配置 | 真下拉 ▼ | 立体声 / 自动检测 / 单声道 | 部分核实（“单声道”中文名待核实） |
| A12 | 输出设备 | 真下拉 ▼ | 动态（系统输出设备）；默认“默认系统设备” | 部分核实（默认项中文名待核实） |
| A13 | 输入设备 | 真下拉 ▼ | 动态（系统麦克风）；默认“默认系统设备” | 部分核实（默认项中文名待核实） |
| A20 | 队伍语音激活模式 | 真下拉 ▼ | 按键说话 / 自动 | 部分核实（“自动”中文名待核实） |

**计数**：44 项中，已核实 12 项，部分核实 29 项，待核实 1 项（K23），删除 2 项（V16 重复、A22 不存在）。实际有效 choice 项为 **42 项**。

---

## 十、附录 B：特工档案 / 英雄档案机制（2026-12-05 第二轮调研，`research-agent-profiles.md`）

机制自 **Patch 3.12（2021-12-07）**起存在，Riot 官方补丁说明标题即 "Agent-specific Keybinds"，沿用至今。

### 机制概述

- 每个特工可以拥有自己的一套按键绑定，与默认键位相互独立；选定某特工进入对局后，游戏使用该特工档案里的键位，不用每次手动改键。
- **上限：每名特工最多 1 个档案**（Riot 原文："You cannot create more than one profile per Agent."）。截至 2026 年约 29 名特工，即理论上限约 29 个特工档案 + 1 个默认档案。
- **默认档案**：始终存在一个“默认（Default）”键位集；没有为某特工建档案时，该特工使用默认键位。特工档案与默认档案是平行关系，改默认档案不会同步改写已建好的特工档案。
- **自动保存**：改动即时自动保存，无保存按钮。
- **适用范围**：仅 PC 键鼠端。

### 入口与界面

- 入口：设置 → **控制（Controls）** → **操作（Actions）** 子标签页，页面顶部偏左。
- 新建：点左上角 **"Create New Agent Profile"** 按钮 → 弹出全部特工列表 → 选择特工 → 进入该特工的键位编辑页，改动自动保存。
- 切换：建好档案后，控制页**左侧出现档案标签列表**，位于默认设置下方；点左侧某个特工的标签即切换到该特工的键位编辑页；点“默认（Default）”标签回到默认键位页。另有搜索框可搜索档案（位置与中文名待核实）。
- **国服中文界面文字本次未找到任何中文来源，全部待核实**：新建按钮、默认档案标签名、删除/复制/还原/搜索等按钮文字，须以国服客户端实拍逐字确认，v4 代码与界面不得直接采用直译。

### 特工档案下的行名变化（识别要点）

- 在特工档案页里，技能行不再显示通用名“技能 1 / 技能 2 / 技能 3 / 终极技能”，而是显示**该特工专属技能名**（如捷特档案：云爆 Cloudburst、刀阵 Blade Storm）。其余行（移动、武器、互动、沟通、界面）行名不变。
- v4 识别时必须先确认当前档案，再按该特工的技能名映射行，不能只按“技能 1/2/3”硬匹配。各特工技能名对照须逐特工（约 29 名 × 4 技能）以游戏内截图核对，本文不列对照表。

### 哪些设置按档案存、哪些不按

| 设置类别 | 是否按特工档案独立存储 |
|---|---|
| **键位（控制页全部行：技能、移动、武器、装备、互动、沟通、界面）** | **是，按档案独立**。改 A 特工的技能键不影响 B 特工，也不影响默认档案 |
| **灵敏度（通用 → 鼠标）** | **否，全局统一** |
| **准星（准星页全部设置）** | **否，全局统一**（准星有自己独立的档案系统，上限 15 个，仅本地存储，与特工档案无关） |
| **视频 / 音频** | **否，全局统一** |

### 新建档案的初始状态（有冲突，待实机判定）

- 说法 A（较可信）：新建时档案初始键位就是创建那一刻的默认键位快照，之后改默认不再同步。依据：Riot 还原规则 "Reverting will reset the keybind to what it was at the time the profile was created"——只有在“创建时档案有一份初始键位快照”时才成立。
- 说法 B（较弱）：新建档案是空白/须手动点“复制默认键位”才有内容。依据：Riot 补丁说明单列“copy your default keybindings to a single profile or all profiles at once”作为独立功能。
- **v4 在新建档案流程上不得假定任一说法**：新建后必须回读校验新建档案的每一行键位，不得假定它等于默认。

### 档案管理操作（Riot 3.12 补丁说明原文）

| 操作 | 英文原文 |
|---|---|
| 新建 | create keybind profiles for each Agent |
| 删除 | delete keybind profiles（删除后该特工恢复使用默认键位） |
| 搜索 | search for keybind profiles |
| 复制默认键位到单个档案 | copy your default keybindings to a single profile |
| 复制默认键位到全部档案 | copy your default keybindings to all profiles at once |
| 冲突提示 | 改键冲突时，界面会显示该键还被绑到哪些项上 |
| 单项还原 | revert individual changes；还原恢复到**该档案创建时**的键位，不是恢复到 Riot 出厂默认 |

### 存储位置（第三方结论，多源一致，非 Riot 官方原文）

- 键位（含特工档案）：Riot 账号云端同步（主）+ 本地 `%LOCALAPPDATA%\VALORANT\Saved\Config\<账号文件夹>\WindowsClient\` 下的键位文件及 `BackupKeybinds` 备份文件。**v4 只读参考，不得直接改写该文件**（Riot 未公开格式，且 Vanguard 环境下改本地配置有风险；以游戏内识别 + 游戏内操作为准）。
- 准星档案、视频/显示设置：仅本地，不跟随账号换电脑。
- 换号：特工档案跟随**账号**，不是电脑；新号看不到旧号的档案。v4 换号后须重新识别当前账号的档案列表，不得沿用旧号档案数据。

### v4 处理规则

1. 识别前必须先确认当前档案：控制页左侧档案标签列表中高亮的是当前档案；不得假定当前是默认档案。
2. 按档案分别读键位：数据结构以（档案 → 行 → 键位）组织，不得用一张全局键位表覆盖所有档案。
3. 应用时按档案走：要改某特工的键，先在游戏内切到该特工档案，再改对应行；切档案前校验当前档案名，名不对不上，绝不跨档案套用；应用完逐档案报告。
4. v4 不提供删除档案、"Reset Controls to Default"（作用范围待核实：只重置当前档案还是全部档案）、一键还原档案功能；均由用户在游戏内手动操作。
5. 改键后若游戏内弹出冲突提示（某键已绑到其他项），v4 须把冲突原文报给用户，由用户决定，不得擅自解绑其他项。
6. 跨档案一致性提醒：移动、武器、换弹、互动、语音等非技能键，setup.gg 建议各档案保持一致；v4 在应用某特工档案时，如发现其移动/武器键与默认档案不一致，应向用户提示（仅提示，不自动改）。
7. 准星档案不要与特工档案混淆：两者是完全独立的两套档案系统（准星档案在准星页、上限 15 个、仅本地存储；特工档案在控制页、每特工 1 个、跟随账号）。v4 的界面与数据结构须分开。
