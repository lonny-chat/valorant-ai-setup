# 无畏契约设置完整清单 v4.1（国服 / 中文客户端）

- 生成日期：2026-12-05（v4.1 逐字校对版）
- 基线版本：PC 端 Patch 11.06（2025-09）至 Patch 13.06 / 13.08 / 13.10
- 来源：三份分项调研交叉核对（`research-controls.md`、`research-crosshair-video-audio.md`、`research-general-ui.md`）+ v4.1 用户 40 张国服实拍逐字校对（见文末第十一节）
- **共计 298 项**（通用 33、控制 82、准星 45、画面 55、音频 32、观战 51；K59–K69 与 K94–K113 属观战-控制子页，ID 仍以 K 开头）
- v3.1 只有 84 项；v4 234 项（新增 150 项）；**v4.1 298 项**（改名 100+ 处、新增 66 项、删除 C23/C34）
- 状态说明：
  - **已核实（实拍）**：中文名以用户 2026-12-05 的 40 张国服实拍逐字确认为准
  - **已核实**：中文名有中文来源逐字佐证（游民星空职业选手设置页、虎扑等），或第二来源复核一致
  - **待核实**：未在用户实拍里出现，中文名暂无逐字对应的国服游戏内文字，须以国服客户端实机截图逐项打勾；代码里照常收录（识别不到就保持“未知”，绝不写默认值），不影响使用
- 顶层标签页顺序（游戏内实际顺序）：通用 → 控制 → 准星 → 画面 → 音频 → 观战
- 类型：key=键位 / slider=滑杆或数字输入 / toggle=开关 / choice=下拉多选 / action=按钮入口（识别跳过）/ mirror=镜像集合

> 注意：本文件 v4 原文的表格部分在 v4.1 编辑时被一次误操作覆盖，已用当前 `settings_data.py`（v4.1 已验证数据）重新生成；
> 下表即 v4.1 校对后的权威清单，与代码完全一致。v4 历史散文（第七至十节原文）未能恢复，见第十一节前的说明，原始调研见 `research-*.md`。

## 一、通用（General）— 33 项

分区顺序：辅助功能 → 鼠标 → 地图 → 隐私 → 用户界面 → 内容过滤 → 网络

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| G01 | 辅助功能 | 文本语言 | Text Language | choice | 待核实 |
| G02 | 辅助功能 | 敌人高亮色 | Enemy Highlight Color | choice | 已核实（实拍） |
| G03 | 鼠标 | 灵敏度 | Sensitivity: Aim | slider | 已核实（实拍） |
| G04 | 鼠标 | 狙击开镜灵敏度倍数 | Scoped Sensitivity Multiplier | slider | 已核实（实拍） |
| G05 | 鼠标 | 开镜灵敏度倍数 | ADS Sensitivity Multiplier | slider | 已核实（实拍） |
| G06 | 鼠标 | 反转鼠标 | Invert Mouse | toggle | 已核实（实拍） |
| G07 | 地图 | 旋转 | Rotate | choice | 已核实（实拍） |
| G08 | 地图 | 固定方位 | Fixed Orientation | choice | 已核实（实拍） |
| G09 | 地图 | 小地图尺寸 | Minimap Size | slider | 已核实（实拍） |
| G10 | 地图 | 小地图缩放 | Minimap Zoom | slider | 已核实（实拍） |
| G11 | 地图 | 保持玩家居中 | Keep Player Centered | toggle | 已核实（实拍） |
| G12 | 地图 | 小地图视野范围 | Minimap Vision Cones | toggle | 已核实（实拍） |
| G13 | 地图 | 显示地图区域名称 | Show Map Region Names | choice | 已核实（实拍） |
| G14 | 隐私 | 对房间外的玩家隐藏我的玩家昵称 | Hide My Riot ID from Players Outside My Party | toggle | 已核实（实拍） |
| G15 | 隐私 | 房间以外的玩家使用英雄名称 | Use Generic Names for Players Outside My Party | toggle | 已核实（实拍） |
| G16 | 隐私 | 自动拒绝好友请求 | Auto-Reject Friend Requests | toggle | 已核实（实拍） |
| G17 | 隐私 | 仅允许好友发送游戏内组队邀请 | Only Allow In-Game Party Requests from Friends | toggle | 已核实（实拍） |
| G18 | 用户界面 | 显示新手提示 | Show New Player Tips | toggle | 已核实（实拍） |
| G19 | 用户界面 | 第一人称惯用手 | First Person Handedness | choice | 已核实（实拍） |
| G20 | 用户界面 | 隐藏游戏内用户界面 | Hide User Interface In Game | toggle | 已核实（实拍） |
| G21 | 用户界面 | 总是显示物品栏 | Always Show Inventory | toggle | 已核实（实拍） |
| G22 | 用户界面 | 玩家装备总是可见 | Player Loadouts Always Visible | toggle | 已核实（实拍） |
| G23 | 用户界面 | 循环切换上/下个武器 | Cycle to Next/Prev Weapon Wraps Inventory | toggle | 已核实（实拍） |
| G24 | 用户界面 | 循环切换上/下个武器（含爆能器） | Cycle to Next/Prev Weapon Includes Spike | toggle | 已核实（实拍） |
| G25 | 用户界面 | 不稳定提示（网络等） | Instability Indicators | toggle | 已核实（实拍） |
| G26 | 用户界面 | 显示弹道 | Show Bullet Tracers | toggle | 待核实 |
| G27 | 用户界面 | 显示观战者数量 | Show Spectator Count | toggle | 待核实 |
| G28 | 用户界面 | 隐藏轮廓和菲涅尔效果 | Hide Outlines and Fresnel | toggle | 待核实 |
| G29 | 内容过滤 | 显示成熟内容 | Show Mature Content | toggle | 待核实 |
| G30 | 内容过滤 | 显示尸体 | Show Corpses | toggle | 待核实 |
| G31 | 内容过滤 | 显示血液 | Show Blood | toggle | 待核实 |
| G32 | 网络 | 网络缓冲 | Network Buffering | choice | 待核实 |
| G33 | 隐私 | 已屏蔽玩家 | Blocked Players | action | 已核实（实拍） |

## 二、控制（Controls）— 82 项

分区顺序：技能 → 移动 → 自定义游戏移动 → 武器 → 装备 → 互动 → 沟通 → 界面

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| K01 | 技能 | 使用/装备技能 1 | Use/Equip Ability: 1 | key | 已核实（实拍） |
| K02 | 技能 | 使用/装备技能 2 | Use/Equip Ability: 2 | key | 已核实（实拍） |
| K03 | 技能 | 使用/装备技能 3 | Use/Equip Ability: 3 | key | 已核实（实拍） |
| K04 | 技能 | 使用/装备技能：终极技能 | Use/Equip Ability: Ultimate | key | 已核实（实拍） |
| K05 | 移动 | 前进 | Forward | key | 已核实（实拍） |
| K06 | 移动 | 后退 | Back | key | 已核实（实拍） |
| K07 | 移动 | 向左平移 | Strafe Left | key | 已核实（实拍） |
| K08 | 移动 | 向右平移 | Strafe Right | key | 已核实（实拍） |
| K09 | 移动 | 默认移动模式 | Default Movement Mode | choice | 已核实（实拍） |
| K10 | 移动 | 步行 | Walk | key | 已核实（实拍） |
| K11 | 移动 | 切换行走 | Toggle Walk | toggle | 已核实（实拍） |
| K12 | 移动 | 跳跃 | Jump | key | 已核实（实拍） |
| K13 | 移动 | 蹲伏（按住） | Crouch | key | 已核实（实拍） |
| K14 | 移动 | 短按切换蹲伏 | Toggle Crouch | toggle | 已核实（实拍） |
| K15 | 移动 | 向上飞 | Fly Up | key | 已核实（实拍） |
| K16 | 移动 | 向下飞 | Fly Down | key | 已核实（实拍） |
| K17 | 自定义游戏移动 | 切换秘技：幽灵模式 | Toggle Cheat: Ghost | key | 已核实（实拍） |
| K18 | 武器 | 射击 | Fire | key | 已核实（实拍） |
| K19 | 武器 | 辅助射击 | Alternate Fire | key | 已核实（实拍） |
| K70 | 武器 | 切换变焦倍率 | Toggle Zoom Level | key | 已核实（实拍） |
| K20 | 武器 | 开镜瞄准 | Aim Down Sights | choice | 已核实（实拍） |
| K21 | 武器 | 狙击枪瞄准 | Sniper Rifle Aim | choice | 已核实（实拍） |
| K22 | 武器 | 狙击变焦 | Operator Zoom | choice | 已核实（实拍） |
| K23 | 武器 | 狙击变焦（按住） | Operator Zoom (Hold) | choice | 已核实（实拍） |
| K24 | 武器 | 自动重新开镜 | Auto Re-enter Scope | toggle | 已核实（实拍） |
| K25 | 武器 | 换弹 | Reload | key | 已核实（实拍） |
| K26 | 装备 | 装备主要武器 | Equip Primary Weapon | key | 已核实（实拍） |
| K27 | 装备 | 装备次要武器 | Equip Secondary Weapon | key | 已核实（实拍） |
| K28 | 装备 | 装备近战武器 | Equip Melee Weapon | key | 已核实（实拍） |
| K29 | 装备 | 装备爆能器 | Equip Spike | key | 已核实（实拍） |
| K30 | 装备 | 切换至下个武器 | Cycle to Next Weapon | key | 已核实（实拍） |
| K31 | 装备 | 切换至上个武器 | Cycle to Previous Weapon | key | 已核实（实拍） |
| K32 | 装备 | 装备最近使用武器 | Equip Last Used Item | key | 已核实（实拍） |
| K33 | 装备 | 丢弃装备的物品 | Drop Equipped Item | key | 已核实（实拍） |
| K34 | 装备 | 自动装备优先武器 | Auto-Equip Prioritizes | choice | 已核实（实拍） |
| K71 | 装备 | 自动装备跳过近战武器 | Auto-Equip Skips Melee Weapon | toggle | 已核实（实拍） |
| K35 | 互动 | 查看 | Inspect | key | 已核实（实拍） |
| K36 | 互动 | 使用物品（按住） | Use Object | key | 已核实（实拍） |
| K37 | 互动 | 使用爆能器（安放或拆除） | Use Spike (Plant or Defuse) | key | 已核实（实拍） |
| K38 | 互动 | 使用物品（点击）/打开个性表达轮盘（按住） | Use Item (Tap) / Open Expression Wheel (Hold) | key | 已核实（实拍） |
| K39 | 互动 | 打开个性表达轮盘（按住） | Expression Wheel Open on Hold | toggle | 已核实（实拍） |
| K72 | 互动 | 个性表达轮盘延迟（毫秒） | Expression Wheel Hold Delay (ms) | slider | 已核实（实拍） |
| K73 | 互动 | 打开个性表达轮盘 | Open Expression Wheel | key | 已核实（实拍） |
| K40 | 沟通 | 房间语音按住发言键 | Party Voice Push to Talk | key | 已核实（实拍） |
| K41 | 沟通 | 队伍语音按住发言键 | Team Voice Push to Talk | key | 已核实（实拍） |
| K74 | 沟通 | 房间语音回合静音键 | Party Voice Round Mute Key | key | 已核实（实拍） |
| K75 | 沟通 | 队伍语音回合静音键 | Team Voice Round Mute Key | key | 已核实（实拍） |
| K76 | 沟通 | 聊天中显示战术呼叫 | Show Tactical Callouts in Chat | toggle | 已核实（实拍） |
| K77 | 沟通 | 不文明语言过滤 | Profanity Filter | toggle | 已核实（实拍） |
| K42 | 沟通 | 信号（点击）/信号轮盘（长按） | Ping (Tap) / Ping Wheel (Hold) | key | 已核实（实拍） |
| K78 | 沟通 | 信号：小心 | Ping: Caution | key | 已核实（实拍） |
| K79 | 沟通 | 信号：我盯防这里 | Ping: Watching Here | key | 已核实（实拍） |
| K80 | 沟通 | 信号：请求支援 | Ping: Need Support | key | 已核实（实拍） |
| K81 | 沟通 | 信号：听我指令 | Ping: Follow My Lead | key | 已核实（实拍） |
| K43 | 沟通 | 快捷指令菜单目录 | Radio Command Menu Index | key | 已核实（实拍） |
| K82 | 沟通 | 打开战斗快捷指令菜单 | Open Combat Radio Menu | key | 已核实（实拍） |
| K83 | 沟通 | 打开战术快捷指令菜单 | Open Tactical Radio Menu | key | 已核实（实拍） |
| K84 | 沟通 | 打开社交快捷指令菜单 | Open Social Radio Menu | key | 已核实（实拍） |
| K85 | 沟通 | 打开战略快捷指令菜单 | Open Strategic Radio Menu | key | 已核实（实拍） |
| K44 | 沟通 | 快捷指令轮盘目录 | Radio Command Wheel Index | key | 已核实（实拍） |
| K86 | 沟通 | 战斗/战术快捷指令轮盘 | Combat/Tactical Radio Wheel | key | 已核实（实拍） |
| K87 | 沟通 | 社交快捷指令轮盘 | Social Radio Wheel | key | 已核实（实拍） |
| K88 | 沟通 | 战略快捷指令轮盘 | Strategic Radio Wheel | key | 已核实（实拍） |
| K45 | 沟通 | 打开队伍聊天 | Open Team Chat | key | 待核实 |
| K46 | 沟通 | 打开小队聊天 | Open Party Chat | key | 待核实 |
| K47 | 沟通 | 打开全体聊天 | Open All Chat | key | 待核实 |
| K48 | 沟通 | 信号轮盘按住延迟（毫秒） | Ping Wheel Hold Delay | slider | 已核实（实拍） |
| K49 | 界面 | 显示队友装备（按住） | Show Teammate Loadouts (Hold) | key | 已核实（实拍） |
| K50 | 界面 | 战斗记录 | Combat Report | key | 已核实（实拍） |
| K51 | 界面 | 技能描述提示 | Agent Ability Tooltip | key | 已核实（实拍） |
| K52 | 界面 | 打开军械库（按住） | Open Armory | key | 已核实（实拍） |
| K53 | 界面 | 打开地图（切换） | Open Map (Toggle) | key | 已核实（实拍） |
| K54 | 界面 | 打开地图（按住） | Open Map (Hold) | key | 已核实（实拍） |
| K55 | 界面 | 显示计分板（按住） | Show Scoreboard (Hold) | key | 已核实（实拍） |
| K56 | 界面 | 显示鼠标光标 | Toggle Mouse Cursor | key | 已核实（实拍） |
| K89 | 界面 | 启用实时诊断 | Enable Live Diagnostics | toggle | 已核实（实拍） |
| K90 | 界面 | 转储诊断数据 | Dump Diagnostic Data | key | 已核实（实拍） |
| K57 | 界面 | 投票选项 1 | Vote Option 1 | key | 已核实（实拍） |
| K58 | 界面 | 投票选项 2 | Vote Option 2 | key | 已核实（实拍） |
| K91 | 界面 | 投票选项 3 | Vote Option 3 | key | 已核实（实拍） |
| K92 | 界面 | 投票选项 4 | Vote Option 4 | key | 已核实（实拍） |
| K93 | 回放选项 | 添加书签 | Add Bookmark | key | 已核实（实拍） |

## 三、准星（Crosshair）— 45 项

分区顺序：准星配置文件 → 通用 → 主准星 → 主准星 / 内线 → 主准星 / 外线 → 瞄准（ADS）→ 狙击镜

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| C01 | 准星配置文件 | 准星配置文件 | Crosshair Profile | choice | 已核实（实拍） |
| C02 | 准星配置文件 | 导入配置文件代码 | Import Profile Code | action | 已核实（实拍） |
| C03 | 准星配置文件 | 导出 / 复制配置文件代码 | Export Profile Code | action | 已核实（实拍） |
| C04 | 准星配置文件 | 删除配置文件 | Delete Profile | action | 已核实（实拍） |
| C05 | 通用 | 使用高级选项 | Use Advanced Options | toggle | 已核实（实拍） |
| C06 | 通用 | 显示被观看的玩家的准星 | Show Spectated Player's Crosshair | toggle | 已核实（实拍） |
| C07 | 通用 | 准星随着射击误差渐隐 | Fade Crosshair With Firing Error | toggle | 已核实（实拍） |
| C08 | 通用 | 使用我的主要准星覆盖所有主要准星 | Override All Primary Crosshairs With My Primary Crosshair | toggle | 已核实（实拍） |
| C09 | 通用 | 开镜使用基础准星 | Copy Primary Crosshair | toggle | 已核实（实拍） |
| C47 | 通用 | 禁用准星 | Disable Crosshair | toggle | 已核实（实拍） |
| C10 | 主准星 | 准星颜色 | Crosshair Color | choice | 已核实（实拍） |
| C11 | 主准星 | 自定义颜色 | Custom Color | slider | 已核实（实拍） |
| C12 | 主准星 | 轮廓 | Outlines | toggle | 已核实（实拍） |
| C13 | 主准星 | 轮廓不透明度 | Outline Opacity | slider | 已核实（实拍） |
| C14 | 主准星 | 轮廓厚度 | Outline Thickness | slider | 已核实（实拍） |
| C15 | 主准星 | 中心点 | Center Dot | toggle | 已核实（实拍） |
| C16 | 主准星 | 中心点不透明度 | Center Dot Opacity | slider | 已核实（实拍） |
| C17 | 主准星 | 中心点厚度 | Center Dot Thickness | slider | 已核实（实拍） |
| C18 | 主准星 | 用准星偏移代替射击误差偏移 | Override Firing Error Offset With Crosshair Offset | toggle | 已核实（实拍） |
| C19 | 主准星 / 内线 | 显示内线 | Show Inner Lines | toggle | 已核实（实拍） |
| C20 | 主准星 / 内线 | 内线不透明度 | Inner Line Opacity | slider | 已核实（实拍） |
| C21 | 主准星 / 内线 | 内线长度 | Inner Line Length | slider | 已核实（实拍） |
| C22 | 主准星 / 内线 | 允许垂直缩放 | Inner Line Vertical Length | choice | 已核实（实拍） |
| C24 | 主准星 / 内线 | 内线厚度 | Inner Line Thickness | slider | 已核实（实拍） |
| C25 | 主准星 / 内线 | 内线偏移 | Inner Line Offset | slider | 已核实（实拍） |
| C26 | 主准星 / 内线 | 内线移动误差 | Inner Line Movement Error | toggle | 已核实（实拍） |
| C27 | 主准星 / 内线 | 内线移动误差倍数 | Inner Line Movement Error Multiplier | slider | 待核实 |
| C28 | 主准星 / 内线 | 内线射击误差 | Inner Line Firing Error | toggle | 已核实（实拍） |
| C29 | 主准星 / 内线 | 内线射击误差倍数 | Inner Line Firing Error Multiplier | slider | 待核实 |
| C30 | 主准星 / 外线 | 显示外线 | Show Outer Lines | toggle | 已核实（实拍） |
| C31 | 主准星 / 外线 | 外线不透明度 | Outer Line Opacity | slider | 已核实（实拍） |
| C32 | 主准星 / 外线 | 外线长度 | Outer Line Length | slider | 已核实（实拍） |
| C33 | 主准星 / 外线 | 允许垂直缩放 | Outer Line Vertical Length | choice | 已核实（实拍） |
| C35 | 主准星 / 外线 | 外线厚度 | Outer Line Thickness | slider | 已核实（实拍） |
| C36 | 主准星 / 外线 | 外线偏移 | Outer Line Offset | slider | 已核实（实拍） |
| C37 | 主准星 / 外线 | 外线移动误差 | Outer Line Movement Error | toggle | 已核实（实拍） |
| C38 | 主准星 / 外线 | 外线移动误差倍数 | Outer Line Movement Error Multiplier | slider | 待核实 |
| C39 | 主准星 / 外线 | 外线射击误差 | Outer Line Firing Error | toggle | 已核实（实拍） |
| C40 | 主准星 / 外线 | 外线射击误差倍数 | Outer Line Firing Error Multiplier | slider | 待核实 |
| C41 | 瞄准（ADS） | 瞄准准星（镜像集合） | Aim Down Sights Crosshair | mirror | 已核实（实拍） |
| C42 | 狙击镜 | 中心点 | Sniper Scope Center Dot | toggle | 已核实（实拍） |
| C43 | 狙击镜 | 中心点颜色 | Sniper Scope Center Dot Color | choice | 已核实（实拍） |
| C44 | 狙击镜 | 自定义颜色 | Sniper Scope Center Dot Custom Color | slider | 已核实（实拍） |
| C45 | 狙击镜 | 中心点厚度 | Sniper Scope Center Dot Thickness | slider | 已核实（实拍） |
| C46 | 狙击镜 | 中心点不透明度 | Sniper Scope Center Dot Opacity | slider | 已核实（实拍） |

## 四、画面（Video）— 55 项

分区顺序：通用 → 图形质量 → 数据 → 游戏数据

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| V01 | 通用 | 显示模式 | Display Mode | choice | 已核实（实拍） |
| V02 | 通用 | 分辨率 | Resolution | choice | 已核实（实拍） |
| V03 | 通用 | 显示器 | Monitor | choice | 已核实（实拍） |
| V04 | 通用 | 宽高比 | Aspect Ratio | choice | 待核实 |
| V05 | 通用 | 拉伸模式 | Aspect Ratio Method | choice | 已核实（实拍） |
| V06 | 通用 | 使用电池时限制FPS | Limit FPS on Battery | toggle | 已核实（实拍） |
| V07 | 通用 | 使用电池时FPS上限 | Max FPS on Battery | slider | 已核实（实拍） |
| V08 | 通用 | 限制菜单FPS | Limit FPS in Menus | toggle | 已核实（实拍） |
| V09 | 通用 | 菜单FPS上限 | Max FPS in Menus | slider | 已核实（实拍） |
| V10 | 通用 | 后台运行时限制FPS | Limit FPS in Background | toggle | 已核实（实拍） |
| V11 | 通用 | 后台运行时FPS上限 | Max FPS in Background | slider | 已核实（实拍） |
| V12 | 通用 | 总是限制帧率 | Limit FPS Always | toggle | 已核实（实拍） |
| V13 | 通用 | 始终最高FPS | Max FPS Always | slider | 已核实（实拍） |
| V14 | 通用 | NVIDIA Reflex 低延迟 | NVIDIA Reflex Low Latency | choice | 待核实 |
| V15 | 通用 | AMD Anti-Lag 2 | AMD Anti-Lag 2 | toggle | 已核实（实拍） |
| V17 | 图形质量 | 多线程渲染 | Multithreaded Rendering | toggle | 已核实（实拍） |
| V18 | 图形质量 | 材质质量 | Material Quality | choice | 已核实（实拍） |
| V19 | 图形质量 | 纹理质量 | Texture Quality | choice | 已核实（实拍） |
| V20 | 图形质量 | 细节质量 | Detail Quality | choice | 已核实（实拍） |
| V21 | 图形质量 | 界面质量 | UI Quality | choice | 已核实（实拍） |
| V22 | 图形质量 | 渐晕 | Vignette | toggle | 已核实（实拍） |
| V23 | 图形质量 | 垂直同步 | V-Sync | toggle | 已核实（实拍） |
| V24 | 图形质量 | 抗锯齿 | Anti-Aliasing | choice | 已核实（实拍） |
| V25 | 图形质量 | 各向异性过滤 | Anisotropic Filtering | choice | 已核实（实拍） |
| V26 | 图形质量 | 提高清晰度 | Improve Clarity | toggle | 已核实（实拍） |
| V27 | 图形质量 | 实验性锐化 | Experimental Sharpening | toggle | 已核实（实拍） |
| V28 | 图形质量 | 泛光质量 | Bloom | toggle | 已核实（实拍） |
| V29 | 图形质量 | 失真 | Distortion | toggle | 已核实（实拍） |
| V30 | 图形质量 | 投射阴影 | Cast Shadows | toggle | 已核实（实拍） |
| V47 | 数据 | 所选预设 | Selected Preset | choice | 已核实（实拍） |
| V48 | 数据 | 数据信息可见度等级 | Data Visibility Level | choice | 已核实（实拍） |
| V31 | 数据 | 客户端 FPS | Client FPS | choice | 已核实（实拍） |
| V32 | 数据 | 服务器刷新率 | Server Tick Rate | choice | 已核实（实拍） |
| V33 | 数据 | 总帧时间 | Total Frame Time | choice | 已核实（实拍） |
| V34 | 数据 | CPU（游戏）时间 | CPU Frame Time | choice | 已核实（实拍） |
| V35 | 数据 | CPU（渲染）时间 | GPU Frame Time | choice | 已核实（实拍） |
| V41 | 数据 | CPU（RHI）时间 | CPU (RHI) Time | choice | 已核实（实拍） |
| V42 | 数据 | 闲置时间 | Idle Time | choice | 已核实（实拍） |
| V43 | 数据 | 已用物理内存 | Used Physical Memory | choice | 已核实（实拍） |
| V44 | 数据 | CPU等待显卡时间 | CPU Wait for GPU Time | choice | 已核实（实拍） |
| V45 | 数据 | 可用物理内存 | Available Physical Memory | choice | 已核实（实拍） |
| V46 | 数据 | 输入延迟 | Input Latency | choice | 已核实（实拍） |
| V36 | 数据 | 网络往返时间 | Network RTT | choice | 已核实（实拍） |
| V37 | 数据 | 网络往返时间 + 处理延迟 | Network RTT + Processing Delays | choice | 已核实（实拍） |
| V38 | 数据 | 网络往返抖动 | Network RTT Jitter | choice | 已核实（实拍） |
| V39 | 数据 | 丢包 | Packet Loss | choice | 已核实（实拍） |
| V40 | 数据 | 网络往返时间平均值 / 最大值 | Network RTT Avg / Max | choice | 待核实 |
| V49 | 游戏数据 | 传入丢包 | Incoming Packet Loss | choice | 已核实（实拍） |
| V50 | 游戏数据 | 传出丢包 | Outgoing Packet Loss | choice | 已核实（实拍） |
| V51 | 游戏数据 | 丢包（总共） | Packet Loss (Total) | choice | 已核实（实拍） |
| V52 | 游戏数据 | 收包速率 | Packets Received Rate | choice | 已核实（实拍） |
| V53 | 游戏数据 | 发包速率 | Packets Sent Rate | choice | 已核实（实拍） |
| V54 | 游戏数据 | 已上传数据 | Data Uploaded | choice | 已核实（实拍） |
| V55 | 游戏数据 | 传出包大小 | Outgoing Packet Size | choice | 已核实（实拍） |
| V56 | 游戏数据 | 射击误差 | Firing Error | choice | 已核实（实拍） |

## 五、音频（Audio）— 32 项

分区顺序：音效 → 语音聊天 → 语音

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| A01 | 音效 | 主音量 | Master Volume | slider | 已核实（实拍） |
| A02 | 音效 | 音效 | Sound Effects Volume | slider | 已核实（实拍） |
| A03 | 音效 | 语音 | Voice-over Volume | slider | 已核实（实拍） |
| A04 | 音效 | 英雄ID预览 | Video Volume | slider | 已核实（实拍） |
| A30 | 音效 | 商店视频 | Store Video | slider | 已核实（实拍） |
| A05 | 音效 | 全部音乐总音量 | All Music Master Volume | slider | 已核实（实拍） |
| A06 | 音效 | 菜单和大厅音乐音量 | Menu and Lobby Music Volume | slider | 已核实（实拍） |
| A07 | 音效 | 英雄选择音乐音量 | Agent Select Music Volume | slider | 已核实（实拍） |
| A08 | 音效 | 玩家发言时调低音乐音量 | VOIP Ducks Music | toggle | 已核实（实拍） |
| A09 | 音效 | 当切出游戏窗口时将音乐静音 | Mute Music When Game Window Out Of Focus | toggle | 已核实（实拍） |
| A10 | 音效 | 扬声器配置 | Speaker Configuration | choice | 已核实（实拍） |
| A11 | 音效 | 模拟环绕声（HRTF） | Enable HRTF | toggle | 已核实（实拍） |
| A12 | 语音聊天 | 输出设备 | Output Device | choice | 已核实（实拍） |
| A13 | 语音聊天 | 输入设备 | Input Device | choice | 已核实（实拍） |
| A14 | 语音聊天 | 接收音量 | Incoming Volume | slider | 已核实（实拍） |
| A15 | 语音聊天 | 麦克风音量 | Mic Volume | slider | 已核实（实拍） |
| A16 | 语音聊天 | 环回测试 | Loopback Test | toggle | 已核实（实拍） |
| A17 | 语音聊天 | 麦克风灵敏度阀值 | Mic Sensitivity Threshold | slider | 已核实（实拍） |
| A18 | 语音聊天 | 房间语音聊天 | Party Voice Chat | toggle | 已核实（实拍） |
| A19 | 语音聊天 | 自定义游戏期间的房间语音 | Party Voice During Custom Game | toggle | 已核实（实拍） |
| A20 | 语音聊天 | 房间语音激活模式 | Party Voice Activation Mode | choice | 已核实（实拍） |
| A21 | 语音聊天 | 队伍语音聊天 | Team Voice Chat | toggle | 已核实（实拍） |
| A23 | 语音聊天 | 编辑语音聊天按键绑定 | Edit Voice Chat Key Bindings | action | 已核实（实拍） |
| A24 | 语音播报 | 游戏 | Gameplay | toggle | 已核实（实拍） |
| A25 | 语音播报 | 英雄特色语音 | Agent Flavor | toggle | 已核实（实拍） |
| A26 | 语音播报 | 战术呼叫 | Tactical Callout | toggle | 已核实（实拍） |
| A31 | 语音 | 自动战术呼叫 | Automatic Tactical Callout | toggle | 已核实（实拍） |
| A27 | 语音播报 | 表情 | Emotes | toggle | 待核实 |
| A28 | 语音播报 | 语音播报 | Announcer | toggle | 已核实（实拍） |
| A32 | 语音 | 麦宝玩法语音 | Maibao Gameplay Voice | toggle | 已核实（实拍） |
| A33 | 语音 | 麦宝特色语音 | Maibao Flavor Voice | toggle | 已核实（实拍） |
| A29 | 语音播报 | VOIP减弱非战斗语音 | VOIP Ducks Flavor VO | toggle | 已核实（实拍） |

## 六、观战（Viewing）— 51 项

分区顺序：通用观战与回放 → 回放界面（仅回放）→ 观战者 → 回放选项

| # | 分区 | 中文名 | 英文名 | 类型 | 状态 |
|---|---|---|---|---|---|
| K59 | 观战者 | 切换自由摄像头 | Toggle Free Camera | key | 已核实（实拍） |
| K60 | 观战者 | 切换玩家装备可见性 | Toggle Player Loadout Visibility | key | 已核实（实拍） |
| K61 | 观战者 | 切换小地图 | Toggle Minimap | key | 已核实（实拍） |
| K62 | 观战者 | 切换瞄准线 | Toggle Crosshair Lines | key | 已核实（实拍） |
| K63 | 观战者 | 跟随投射物 | Follow Projectile | key | 已核实（实拍） |
| K64 | 观战者 | 所有轮廓 | All Outlines | key | 已核实（实拍） |
| K65 | 观战者 | 队友轮廓 | Teammate Outlines | key | 已核实（实拍） |
| K66 | 观战者 | 敌人轮廓 | Enemy Outlines | key | 已核实（实拍） |
| K67 | 观战者 | 无轮廓 | No Outlines | key | 已核实（实拍） |
| K68 | 观战者 | 观察玩家 1 | Observe Player 1 | key | 已核实（实拍） |
| K69 | 观战者 | 观察玩家 2 | Observe Player 2 | key | 已核实（实拍） |
| K94 | 观战者 | 观察玩家 3 | Observe Player 3 | key | 已核实（实拍） |
| K95 | 观战者 | 观察玩家 4 | Observe Player 4 | key | 已核实（实拍） |
| K96 | 观战者 | 观察玩家 5 | Observe Player 5 | key | 已核实（实拍） |
| K97 | 观战者 | 观察玩家 6 | Observe Player 6 | key | 已核实（实拍） |
| K98 | 观战者 | 观察玩家 7 | Observe Player 7 | key | 已核实（实拍） |
| K99 | 观战者 | 观察玩家 8 | Observe Player 8 | key | 已核实（实拍） |
| K100 | 观战者 | 观察玩家 9 | Observe Player 9 | key | 已核实（实拍） |
| K101 | 观战者 | 观察玩家 10 | Observe Player 10 | key | 已核实（实拍） |
| K102 | 观战者 | 上飞（自由镜头） | Fly Up (Free Camera) | key | 已核实（实拍） |
| K103 | 观战者 | 下飞（自由镜头） | Fly Down (Free Camera) | key | 已核实（实拍） |
| K104 | 观战者 | 右摇杆对角延伸 | Right Stick Diagonal Extension | toggle | 已核实（实拍） |
| K105 | 观战者 | 右摇杆反转Y轴 | Right Stick Invert Y-Axis | toggle | 已核实（实拍） |
| K106 | 观战者 | 循环切换预设自由镜头位置 | Cycle Preset Free Camera Positions | key | 已核实（实拍） |
| K107 | 观战者 | 按住以通过自由镜头观察玩家 | Hold to Observe Player Through Free Camera | key | 已核实（实拍） |
| K108 | 观战者 | 观察下一位玩家（跟随视角） | Observe Next Player (Follow View) | key | 已核实（实拍） |
| K109 | 观战者 | 观察上一位玩家（跟随视角） | Observe Previous Player (Follow View) | key | 已核实（实拍） |
| K110 | 回放选项 | 播放/暂停 | Play/Pause | key | 已核实（实拍） |
| K111 | 回放选项 | 后退5秒 | Rewind 5 Seconds | key | 已核实（实拍） |
| K112 | 回放选项 | 前进5秒 | Forward 5 Seconds | key | 已核实（实拍） |
| K113 | 回放选项 | 切换回放界面 | Toggle Replay Interface | key | 已核实（实拍） |
| S01 | 通用观战与回放 | 隐藏第一人称手臂（仅限观看者） | Hide First Person Arms (Observers Only) | toggle | 已核实（实拍） |
| S02 | 通用观战与回放 | 观看者可根据队伍看到英雄的惯用手设置 | Observers See Agent Handedness Based on Team | toggle | 已核实（实拍） |
| S03 | 通用观战与回放 | 为观看者隐藏观众视角的英雄头像 | Hide the Spectated Agent Portrait for Observers | toggle | 已核实（实拍） |
| S04 | 通用观战与回放 | 对观看者显示全屏致盲效果 | Show Full Screen Blind for Observers | toggle | 已核实（实拍） |
| S05 | 通用观战与回放 | 在小地图上显示玩家按键绑定 | Show Player Keybinds on Minimap | toggle | 已核实（实拍） |
| S06 | 通用观战与回放 | 在超大地图上显示玩家按键绑定 | Show Player Keybinds on Megamap | toggle | 已核实（实拍） |
| S07 | 通用观战与回放 | 使用非透明背景全屏超级地图 | Use Full Screen Megamap with Opaque Background | toggle | 已核实（实拍） |
| S08 | 通用观战与回放 | 准星使用队伍颜色 | Use Team Color for Crosshair Color | toggle | 已核实（实拍） |
| S09 | 通用观战与回放 | 队伍颜色影响观看者HUD界面 | Team Colors Affect HUD for Observers | toggle | 已核实（实拍） |
| S10 | 通用观战与回放 | 观看者自由镜头（快速） | Observer Free Camera Fast Speed | slider | 已核实（实拍） |
| S11 | 通用观战与回放 | 观看者自由镜头（慢速） | Observer Free Camera Slow Speed | slider | 已核实（实拍） |
| S12 | 通用观战与回放 | 观看者按下可切换计分板 | Observer Press To Toggle Scoreboard | toggle | 已核实（实拍） |
| S13 | 通用观战与回放 | 隐藏轮廓与内发光轮廓 | Hide Outlines and Fresnel | toggle | 已核实（实拍） |
| S14 | 回放界面（仅回放） | 在比赛时间线显示击败与被击败的标记线 | Show Lines for Kills & Deaths on Match Timeline | toggle | 已核实（实拍） |
| S15 | 回放界面（仅回放） | 在比赛时间线显示终极技能使用图标 | Show Icons for Ultimate Use on Match Timeline | toggle | 已核实（实拍） |
| S16 | 回放界面（仅回放） | 在比赛时间线显示书签图标 | Show Bookmark Icons on Match Timeline | toggle | 已核实（实拍） |
| S17 | 回放界面（仅回放） | 显示按钮快捷键 | Show Button Shortcuts | toggle | 已核实（实拍） |
| S18 | 回放界面（仅回放） | 观看阵亡玩家 | Spectate Dead Players | toggle | 已核实（实拍） |
| S19 | 回放界面（仅回放） | 在计分板显示比赛最终统计数据 | Show Final Match Stats in Scoreboard | toggle | 已核实（实拍） |
| S20 | 回放界面（仅回放） | 回放系统玩家出装始终可见 | Player Loadouts Always Visible In Replays | toggle | 已核实（实拍） |

---

## 七、存疑未收录（v4 原文未能恢复）

> 本节 v4 原文在 v4.1 编辑时被一次误操作覆盖，未能恢复。原始调研见 `research-*.md`。
> 已知内容：投票选项 3、4 曾列在此节“存疑未收录”，v4.1 实拍（cn-11，F7/F8）证明确实存在，
> 已移入正表为 K91/K92。其余未收录项以 `research-*.md` 为准，不编入代码。

## 八、v3.1 已知错误对照（v4 已改正）

> 本节 v4 原文未能恢复（同上）。v3.1 的 8 处硬错误见 `v4-audit.md` 的 Bug 1–5 与 v4 约束节。

## 九、附录 A：下拉选项类设置项

> 本节 v4 原文未能恢复（同上）。完整调研见 `research-dropdown-options.md`；v4.1 的选项修正见第十一节。

## 十、附录 B：特工档案 / 英雄档案机制

> 本节 v4 原文未能恢复（同上）。完整调研见 `research-agent-profiles.md`；v4.1 机制改动（观战/准星子页导航）见第十一节与 `v4-audit.md`。

---

## 十一、v4.1 逐字校对（2026-12-05，用户 40 张国服实拍）

- 校对基准：用户分辨率 1440x1080；40 张截图：`user-shots/cn-01~39.jpg` + 9 张画面/音频重拍（`~/workspace/user/files/`，2026-12-05 21:53 一批）。清单名称本身与分辨率无关，逐字校对；1440x1080 下标签被挤压/半遮时，按上下文与游戏已知标签推断全名，推断项见“待核实”。
- **总计 298 项**（通用 33、控制 82、准星 45、画面 55、音频 32、观战 51；K59–K69 与 K94–K113 属观战-控制子页，ID 仍以 K 开头）。v4 234 项 → 改名 100+ 处、**新增 66 项**、删除 2 项。
- **英文名一律不动**：v4 的英文名是按英文客户端实测的，v4.1 只改中文名。自测证明改英文名会坏事（把 G23 英文改短后，Dignitas 英文截图的 G23 漏识别，已 revert）。
- 截图文件映射（已纠正的 cn-18~26 旧映射）：cn-01/02 通用；cn-03/08 控制-操作；cn-04/05/12/13/14 控制-沟通；cn-06/07/09 控制-装备；cn-10/11 控制-界面；cn-15/16 准星-主要；cn-17 准星-通用；cn-18/19/20 准星-主要滚动页；cn-21/22/23/26 准星-开镜瞄准；cn-24 画面-通用；cn-25 准星-狙击瞄准；cn-27/28/29/30 查看-控制；cn-31 查看-通用；cn-32=cn-18、cn-33=cn-19、cn-34=cn-20、cn-35≈cn-22/23、cn-36=cn-21、cn-37/38 准星-开镜瞄准滚动页、cn-39 准星-狙击瞄准。画面-图形质量/数据与音频三页在 cn-01~39 里没有，证据是 9 张重拍（RET2_*）：9A5CBC3B 画面-图形质量、8D6F377D/1C35C4A5/50E5FD61 画面-数据、E4863F4F 音频-音效、A10BAD74 音频-语音聊天、B2D6DB30 音频-语音、C97A67A0 画面-通用（与 cn-24 同屏）、E9EBD57B 画面-通用（AMD Anti-Lag 2 完整显示，cn-24 截断）。

### 改名（v4 → v4.1）

**通用（cn-01/02）**：G02 敌军显示颜色→**敌人高亮色**；G03 瞄准灵敏度→**灵敏度**；G04 开镜灵敏度倍率→**狙击开镜灵敏度倍数**；G05 机瞄灵敏度倍数→**开镜灵敏度倍数**；G14 对房间外的玩家隐藏我的名称→**对房间外的玩家隐藏我的玩家昵称**；G17 仅允许好友发送组队邀请→**仅允许好友发送游戏内组队邀请**；G18 显示新手玩家提示→**显示新手提示**；G20 在游戏中隐藏用户界面→**隐藏游戏内用户界面**；G21 始终显示物品栏→**总是显示物品栏**；G22 始终显示玩家装备→**玩家装备总是可见**；G23 切换至上一/下一武器时循环物品栏→**循环切换上/下个武器**；G24 切换武器时包含爆能器→**循环切换上/下个武器（含爆能器）**；G25 不稳定状态指示器→**不稳定提示（网络等）**。

**控制-操作（cn-03/08）**：K11 切换步行→**切换行走**；K13 蹲伏→**蹲伏（按住）**；K14 切换蹲伏→**短按切换蹲伏**；K17 切换作弊：幽灵→**切换秘技：幽灵模式**。

**控制-装备（cn-06/07/09）**：K20 瞄准→**开镜瞄准**；K22 切换瞄准镜倍率→**狙击变焦**；K23 按住切换瞄准镜倍率→**狙击变焦（按住）**；K24 自动重新进入瞄准镜→**自动重新开镜**；K30 切换至下一件武器→**切换至下个武器**；K31 切换至上一件武器→**切换至上个武器**；K34 自动装备优先级→**自动装备优先武器**；K36 使用物件→**使用物品（按住）**；K38 使用物品（轻按）/打开表情轮盘（按住）→**使用物品（点击）/打开个性表达轮盘（按住）**；K39 表情轮盘按住打开→**打开个性表达轮盘（按住）**。

**控制-沟通（cn-04/05/13/14）**：K43 无线电指令菜单索引→**快捷指令菜单目录**；K44 无线电指令轮盘索引→**快捷指令轮盘目录**；K48 信号轮盘按住延迟→**信号轮盘按住延迟（毫秒）**。

**控制-界面（cn-10/11）**：K56 切换鼠标光标→**显示鼠标光标**（“光标”二字被重置图标遮住，按宽度推断，见待核实）。

**观战-控制（cn-27/28/29/30，原 K59–K69 在控制-界面-观战者下是错的，现移到观战-控制子页）**：K59 观战者：切换自由视角→**切换自由摄像头**；K60 观战者：观战玩家 1→**切换玩家装备可见性**；K61 观战者：观战玩家 2→**切换小地图**；K62 观战者：观战玩家 3→**切换瞄准线**；K63 观战者：观战玩家 4→**跟随投射物**；K64 观战者：观战玩家 5→**所有轮廓**；K65 观战者：观战玩家 6→**队友轮廓**；K66 观战者：观战玩家 7→**敌人轮廓**；K67 观战者：观战玩家 8→**无轮廓**；K68 观战者：观战玩家 9→**观察玩家 1**；K69 观战者：观战玩家 10→**观察玩家 2**。

**准星（cn-15/16/17/18~23/25/32~39）**：C06 显示观战准星→**显示被观看的玩家的准星**；C07 开火错误淡出准星→**准星随着射击误差渐隐**；C08 覆盖所有主准星→**使用我的主要准星覆盖所有主要准星**；C09 复制主准星（瞄准时）→**开镜使用基础准星**；C10 颜色→**准星颜色**（“颜色”二字被色块遮住，按色块推断）；C14 轮廓粗细→**轮廓厚度**；C17 中心点粗细→**中心点厚度**；C18 覆盖射击偏差偏移→**用准星偏移代替射击误差偏移**；C22 内线垂直长度→**允许垂直缩放**（choice，未绑定/绑定）；C24 内线粗细→**内线厚度**；C33 外线垂直长度→**允许垂直缩放**（choice）；C35 外线粗细→**外线厚度**；C42 狙击镜中心点→**中心点**；C43 狙击镜中心点颜色→**中心点颜色**；C44 狙击镜中心点自定义颜色→**自定义颜色**；C45 狙击镜中心点粗细→**中心点厚度**；C46 狙击镜中心点不透明度→**中心点不透明度**。

**画面（cn-24 + RET2 画面重拍）**：V06 限制帧率（使用电池时）→**使用电池时限制FPS**；V07 使用电池时最大帧率→**使用电池时FPS上限**；V08 限制帧率（菜单中）→**限制菜单FPS**；V09 菜单中最大帧率→**菜单FPS上限**；V10 限制帧率（后台）→**后台运行时限制FPS**；V11 后台最大帧率→**后台运行时FPS上限**；V12 限制帧率（始终）→**总是限制帧率**；V13 始终最大帧率→**始终最高FPS**；V28 泛光→**泛光质量**；V32 服务器 tick 率→**服务器刷新率**；V34 CPU 帧时间→**CPU（游戏）时间**；V35 GPU 帧时间→**CPU（渲染）时间**；V38 网络往返时间抖动→**网络往返抖动**。

**音频（RET2 音频重拍）**：A01 总音量（主音量）→**主音量**；A02 音效音量→**音效**；A03 旁白音量→**语音**；A04 视频音量→**英雄ID预览**；A07 选角音乐音量→**英雄选择音乐音量**；A08 语音通话降低音乐音量→**玩家发言时调低音乐音量**；A09 窗口失去焦点时静音音乐→**当切出游戏窗口时将音乐静音**；A11 启用 HRTF→**模拟环绕声（HRTF）**；A14 传入语音音量→**接收音量**；A16 回环测试→**环回测试**；A17 麦克风灵敏度阈值→**麦克风灵敏度阀值**（游戏原文就是“阀”）；A18 队伍语音聊天→**房间语音聊天**；A19 自定义游戏中的队伍语音→**自定义游戏期间的房间语音**；A20 队伍语音激活模式→**房间语音激活模式**；A21 团队语音聊天→**队伍语音聊天**；A24 游戏玩法→**游戏**；A25 特工闲聊→**英雄特色语音**；A26 战术播报→**战术呼叫**；A28 播报员→**语音播报**；A29 语音通话降低语音播报音量→**VOIP减弱非战斗语音**。

**观战-通用（cn-31 + RET2 389A85A3）**：S01 隐藏第一人称手臂（仅观战者）→**隐藏第一人称手臂（仅限观看者）**；S02 观战者按队伍显示特工惯用手→**观看者可根据队伍看到英雄的惯用手设置**；S03 对观战者隐藏被观战特工头像→**为观看者隐藏观众视角的英雄头像**；S04 对观战者全屏显示致盲效果→**对观看者显示全屏致盲效果**；S06 在大地图上显示玩家按键绑定→**在超大地图上显示玩家按键绑定**；S07 使用全屏不透明背景大地图→**使用非透明背景全屏超级地图**；S08 准星颜色使用队伍颜色→**准星使用队伍颜色**；S09 队伍颜色影响观战者 HUD→**队伍颜色影响观看者HUD界面**；S10 观战自由镜头移动速度（快速）→**观看者自由镜头（快速）**；S11 观战自由镜头移动速度（慢速）→**观看者自由镜头（慢速）**；S12 观战时按键切换计分板→**观看者按下可切换计分板**；S13 隐藏轮廓和菲涅尔效果→**隐藏轮廓与内发光轮廓**；S14 在比赛时间轴上显示击杀与死亡线→**在比赛时间线显示击败与被击败的标记线**；S15 在比赛时间轴上以图标显示大招使用→**在比赛时间线显示终极技能使用图标**；S16 在比赛时间轴上显示书签图标→**在比赛时间线显示书签图标**；S18 观战已阵亡玩家→**观看阵亡玩家**；S19 在计分板显示最终比赛数据→**在计分板显示比赛最终统计数据**；S20 回放中始终显示玩家装备→**回放系统玩家出装始终可见**。

### 新增 66 项

| ID | 中文名 | 类型 | 证据 |
|---|---|---|---|
| G33 | 已屏蔽玩家（按钮：查看屏蔽玩家列表） | action | cn-02，隐私区 |
| K70 | 切换变焦倍率 | key | cn-06，武器区，鼠标滚轮向下 |
| K71 | 自动装备跳过近战武器 | toggle | cn-07，装备区 |
| K72 | 个性表达轮盘延迟（毫秒） | slider | cn-09，值 125 |
| K73 | 打开个性表达轮盘 | key | cn-09，未绑定 |
| K74 | 房间语音回合静音键 | key | cn-04，未绑定 |
| K75 | 队伍语音回合静音键 | key | cn-04，未绑定 |
| K76 | 聊天中显示战术呼叫 | toggle | cn-05 |
| K77 | 不文明语言过滤 | toggle | cn-05 |
| K78 | 信号：小心 | key | cn-04/05，未绑定 |
| K79 | 信号：我盯防这里 | key | cn-04/05，未绑定 |
| K80 | 信号：请求支援 | key | cn-04/05，未绑定 |
| K81 | 信号：听我指令 | key | cn-04/05，未绑定 |
| K82 | 打开战斗快捷指令菜单 | key | cn-13，未绑定 |
| K83 | 打开战术快捷指令菜单 | key | cn-13，未绑定 |
| K84 | 打开社交快捷指令菜单 | key | cn-13，未绑定 |
| K85 | 打开战略快捷指令菜单 | key | cn-13，未绑定 |
| K86 | 战斗/战术快捷指令轮盘 | key | cn-14，未绑定 |
| K87 | 社交快捷指令轮盘 | key | cn-14，未绑定 |
| K88 | 战略快捷指令轮盘 | key | cn-14，未绑定 |
| K89 | 启用实时诊断 | toggle | cn-10 |
| K90 | 转储诊断数据 | key | cn-10，Home |
| K91 | 投票选项 3 | key | cn-11，F7 |
| K92 | 投票选项 4 | key | cn-11，F8 |
| K93 | 添加书签 | key | cn-11，回放选项区，未绑定 |
| K94–K101 | 观察玩家 3–10 | key | cn-27/28，键位 3/4/5/6/7/8/9/0 |
| K102 | 上飞（自由镜头） | key | cn-29，E |
| K103 | 下飞（自由镜头） | key | cn-29，Q |
| K104 | 右摇杆对角延伸 | toggle | cn-30 |
| K105 | 右摇杆反转Y轴 | toggle | cn-30 |
| K106 | 循环切换预设自由镜头位置 | key | cn-30，= |
| K107 | 按住以通过自由镜头观察玩家 | key | cn-30，左 Shift |
| K108 | 观察下一位玩家（跟随视角） | key | cn-30，] |
| K109 | 观察上一位玩家（跟随视角） | key | cn-30，[ |
| K110 | 播放/暂停 | key | cn-30，空格 |
| K111 | 后退5秒 | key | cn-30，左方向键 |
| K112 | 前进5秒 | key | cn-30，右方向键 |
| K113 | 切换回放界面 | key | cn-30，T |
| C47 | 禁用准星 | toggle | cn-17，准星-通用 |
| V41 | CPU（RHI）时间 | choice | RET2 画面-数据 |
| V42 | 闲置时间 | choice | RET2 画面-数据 |
| V43 | 已用物理内存 | choice | RET2 画面-数据 |
| V44 | CPU等待显卡时间 | choice | RET2 画面-数据 |
| V45 | 可用物理内存 | choice | RET2 画面-数据 |
| V46 | 输入延迟 | choice | RET2 画面-数据 |
| V47 | 所选预设 | choice | RET2 画面-数据，当前 无 |
| V48 | 数据信息可见度等级 | choice | RET2 画面-数据，选项 无/显示文本/显示图表 |
| V49 | 传入丢包 | choice | RET2 画面-数据 |
| V50 | 传出丢包 | choice | RET2 画面-数据 |
| V51 | 丢包（总共） | choice | RET2 画面-数据 |
| V52 | 收包速率 | choice | RET2 画面-数据 |
| V53 | 发包速率 | choice | RET2 画面-数据 |
| V54 | 已上传数据 | choice | RET2 画面-数据 |
| V55 | 传出包大小 | choice | RET2 画面-数据 |
| V56 | 射击误差 | choice | RET2 画面-数据 |
| A30 | 商店视频 | slider | RET2 音频-音效 |
| A31 | 自动战术呼叫 | toggle | RET2 音频-语音 |
| A32 | 麦宝玩法语音 | toggle | RET2 音频-语音（“麦宝”为音译，英文名未知，见待核实） |
| A33 | 麦宝特色语音 | toggle | RET2 音频-语音（同上） |

注：K91/K92 推翻 v4“存疑未收录”的判断——投票选项 3、4 确实存在（F7/F8）。

### 删除 2 项

- **C23 内线长度联动**、**C34 外线长度联动**：游戏内不存在链条图标；联动功能就是“允许垂直缩放”行本身（C22/C33，未绑定/绑定）。v4 是按旧版资料臆测的，删除。

### 选项与控件形态修正

- **G02 敌人高亮色**：选项撤回为 None——实拍只见当前值“黄色（默认/绿色盲配色）”，完整选项列表未展开；v4 的 4 项写法与实拍当前值对不上。需一张点开下拉的截图才能收录。
- **G13 显示地图区域名称**：总是/从不 → **从不 / 仅在购买阶段 / 总是**（三段按钮，cn-02，当前 总是）。
- **G19 第一人称惯用手**：选项 左手/右手 → **左手习惯 / 右手习惯**（cn-02，已确认的 v4 错误）；形态 unknown→segmented。
- **K09 默认移动模式**：跑/步行 → **步行 / 奔跑**（cn-03 顺序，当前 奔跑）。
- **K20 开镜瞄准**：按住/切换 → **长按使用 / 开关模式**（双段，cn-06）；K21 同；K22/K23 循环/切换 → **循环 / 开关模式**。
- **V05 拉伸模式**：填充/信箱模式 → **宽屏 / 填充**（双段，cn-24；“信箱模式”与实拍不符）。
- **V31–V40/V41–V46/V49–V56 数据项**：隐藏/仅文字/仅图表/两者都显示 → **隐藏 / 仅文字 / 仅图像**（三段按钮，RET2 数据页；v4 的 4 档是错的）；形态 dropdown→segmented。V48 数据信息可见度等级：**无 / 显示文本 / 显示图表**（三段，预设=无时禁用）；V47 所选预设：动态列表，当前 无。
- **A20 房间语音激活模式**：按键说话/自动 → **按键发言 / 全自动**（双段，RET2 B2D6DB30，当前 按键发言）；形态 dropdown→segmented。
- **C22/C33 允许垂直缩放**：选项 **未绑定 / 绑定**（双段，cn-19/20）。
- **V18–V21 材质/纹理/细节/界面质量**：形态 dropdown→**segmented**（高/中/低三段按钮，RET2 9A5CBC3B 实拍确认；选项 低/中/高不变）。V24 抗锯齿、V25 各向异性过滤仍是真下拉（MSAA 4x / 8x，带 ▼）。
- **FPS 上限量程**：V07/V09/V11/V13 小数位 1→0（实拍 60/144/30 均无小数）。
- **依赖**：C22/C33 去掉 C23/C34 门；K23 去掉 K22=切换条件（K22 选项已改为 循环/开关模式，旧条件不成立）；A17 门改为 A20=全自动。
- **子标签修正**：控制 操作/装备/**界面/沟通**（v4 顺序错）；画面 **通用**/图形质量/**数据**（v4 误写 常规/统计）；音频 音效/语音聊天/**语音**（v4 误写 语音播报）；新增观战子标签 通用/控制、准星子标签 通用/主要/开镜瞄准/狙击瞄准镜。
- **V01 显示模式永不应用**（v4.1 硬规则，用户定死）：识别可以读、界面可以显示，套用时一律跳过。原因：改成“全屏”（全屏独占）后工具自己抓不到游戏画面，后续识别与套用全部失效。见审计。

### 重名项（同名不同区，匹配按子页分流，不串项）

- **允许垂直缩放**：C22（内线）与 C33（外线）同名同页（主要）。`_match_words` 加同名 fallback：已认领的跳过，取下一个尚未认领的同名项；只认同名候选，不放宽到别的项。
- **中心点 / 中心点不透明度 / 中心点厚度**：主要（C15/C16/C17）与狙击瞄准镜（C42/C45/C46）同名，但分属不同子页，`want` 按子页过滤，不串项。

### 待核实（v4.1 未确认，缺证据，见审计）

- 未在截图里出现过的项，保留 v4 名称待核实：G01、G26–G32、K45/K46/K47（打开队伍/小队/全体聊天）、V04、V14（用户 A 卡，本行不显示）、C27/C29/C38/C40（内线/外线移动/射击误差倍数滑杆）、A27、V40。
- G02 完整选项列表：需一张点开“敌人高亮色”下拉的截图。
- A10 扬声器配置选项（立体声/自动检测/单声道）：闭合下拉未确认，当前值 立体声 2.0。
- V05 英文选项（宽屏/填充 → Widescreen/Fill）：英文原文不确定。
- 麦宝（A32/A33）：英文名未知，只敢写音译。
- 查看-控制页 4 根手柄摇杆滑杆：标签被滑杆遮住，名字无法确认，**未收录**。
- 推断项（有证据但非逐字）：K56 显示鼠标光标（“光标”被重置图标遮住）、C10 准星颜色（“颜色”被色块遮住）、C14/C17 轮廓/中心点厚度（被滑杆遮住，按内线/外线厚度规律推断）、G03 灵敏度（“度”被滑杆半遮）。
- 新增项英文名（K70–K113、G33、C47、V41–V56、A30–A33）为直译，未用英文客户端核实，待核实。

---

## 附录：v4 原文第七至十节（历史记录，2026-12-05 v4 时的 234 项版）

> 2026-12-05 23:43 从 GitHub 提交 c1f3470 的 v4-settings-list.md（498 行）恢复。以下为 v4 原文照录，仅作历史存档；**其中多处已被 v4.1 按用户实拍修正，以 v4.1 正文为准**，主要包括：§7“投票选项 3/4 存疑”——v4.1 已证实存在（K91 投票选项 3 F7、K92 投票选项 4 F8）；§9 G19 选项“左手/右手”——v4.1 已修正为“左手习惯/右手习惯”；§7“视频页‘禁用准星’未证实”——v4.1 已证实存在（C47 禁用准星）；§9 V31–V40 选项“隐藏/仅文字/仅图表/两者都显示”——v4.1 已修正为“隐藏/仅文字/仅图像”三段按钮；§9 准星子标签名“主准星/瞄准（ADS）/狙击镜”——v4.1 已修正为“通用/主要/开镜瞄准/狙击瞄准镜”。

### 七、存疑未收录（不编入 v4 代码）

| 说法 | 结论 |
|---|---|
| 不自动装备近战武器（Do Not Auto-Equip Melee） | 仅 setup.gg 一家提到，其余来源均无此行；疑似误写或新版本新增。暂不实现；若用户游戏内实际有此行，识别时会报“未识别行”，再补。 |
| 投票选项 3 / 投票选项 4（F7/F8） | 仅 v3.1 一家列出；投降/重开投票一般只有 F5 同意 / F6 拒绝，F7/F8 是否真实存在高度存疑。暂不实现。 |
| 原始输入缓冲（Raw Input Buffer） | Patch 11.06 起永久开启、不可配置，设置里已无此项。删除。 |
| 字幕 / 局外结算界面 / 计分板开关 / 击杀信息显示 / 伤害数字 / 血条显示 / 准星跟随 / 屏蔽 / 举报 | 设置菜单里没有这些独立开关，不要编。 |
| 视频页“击杀横幅”/“动态模糊”/“禁用准星” | 多源均未证实属于视频页/准星页，不要编。 |
| 音频“脚步声 / 武器 / 环境音量”独立滑杆 | 均归入音效音量，不要单立项。 |
| “特工”标签页 | 设置界面里没有，特工选择/合约在主客户端，不做。 |

### 八、v3.1 已知错误对照（v4 已改正）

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

### 九、附录 A：下拉选项类设置项（2026-12-05 第二轮调研，research-dropdown-options.md）

#### 控件分三种形态，绝不能一律按“点 ▼ 展开下拉”处理

| 形态 | 特征 | 实拍佐证 | 涉及项 |
|---|---|---|---|
| A. 真下拉（▼） | 关闭时行右侧显示当前值文字，最右侧一个 ▼ 箭头；点开后出现选项列表，当前选中项高亮 | dignitas-general：Text Language 显示 English (United States) + ▼；Enemy Highlight Color 显示 Red (Default) + ▼；Show Map Region Names 显示 Always + ▼；dignitas-video：Resolution / Display Mode / Monitor 均显示值 + ▼；dignitas-crosshair：Crosshair Color 显 Green + ▼；hupu-1：显示地图区域名称 显示 总是 + ▼ | G01、G02、G13、C01、C10、C43、V01、V02、V03、V04、V14、V18–V21、V24、V25、V31–V40、A10、A12、A13、A20（共 33 项） |
| B. 双段分段按钮 | 两个选项并排各占一半行宽，当前选中项底色变亮高亮，另一项变暗；没有 ▼，没有展开列表 | hupu-1（国服实拍）：旋转行 旋转 \| 固定，旋转高亮；固定方位行 保持一致 \| 基于面向，基于面向高亮；dignitas-video：Aspect Ratio Method 行 Letterbox \| Fill，Letterbox 高亮；dignitas-controls：Default Movement Mode 行 Walk \| Run，Run 高亮 | G07、G08、K09、V05（4 项，全部实拍确认） |
| C. 开关式双段按钮（On/Off） | 与 B 同形，但选项固定为 开/关；清单里标为 toggle，不在 choice 项内，仅作对照 | hupu-1/hupu-2、dignitas 全页 | —— |

- 展开态待核实：本次没有任何一张实拍截图拍到下拉框“展开后”的样子（选项列表、选中项高亮样式）。任务书所述“打开后选中项高亮”按常规 UI 规律采信，展开态的具体外观（列表位置、行高、选中项标记方式）须以国服客户端实机确认。
- 关闭态显示方式（通用规律，实拍确认）：真下拉行关闭时，右侧值区显示当前选项的完整文字（左对齐于值区），最右侧一个小的 ▼ 箭头；分段按钮行关闭时即为最终形态，选中项底色亮、未选中项底色暗，无 ▼。
- 识别与应用：真下拉——先读关闭态当前值，再点开读全部选项 + 亮度采样定选中项交叉核对，最后点已选中项关闭（不改值）；应用时点开下拉、点目标选项、回读关闭态值确认。分段按钮——直接点目标选项所在的一半，再亮度采样 + 回读确认，绝不点开下拉。完整识别（点开全部下拉）与日常快速识别分模式，见审计文档速度一节。

#### 全部 choice 项选项表（42 项有效；V16、A22 已删除，见第二节修正说明）

| # | 项（中文名） | 形态 | 选项（中文 / 英文，按游戏内顺序） | 状态 |
|---|---|---|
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

计数：44 项中，已核实 12 项，部分核实 29 项，待核实 1 项（K23），删除 2 项（V16 重复、A22 不存在）。实际有效 choice 项为 42 项。

### 十、附录 B：特工档案 / 英雄档案机制（2026-12-05 第二轮调研，research-agent-profiles.md）

机制自 Patch 3.12（2021-12-07）起存在，Riot 官方补丁说明标题即 "Agent-specific Keybinds"，沿用至今。

#### 机制概述

- 每个特工可以拥有自己的一套按键绑定，与默认键位相互独立；选定某特工进入对局后，游戏使用该特工档案里的键位，不用每次手动改键。
- 上限：每名特工最多 1 个档案（Riot 原文："You cannot create more than one profile per Agent."）。截至 2026 年约 29 名特工，即理论上限约 29 个特工档案 + 1 个默认档案。
- 默认档案：始终存在一个“默认（Default）”键位集；没有为某特工建档案时，该特工使用默认键位。特工档案与默认档案是平行关系，改默认档案不会同步改写已建好的特工档案。
- 自动保存：改动即时自动保存，无保存按钮。
- 适用范围：仅 PC 键鼠端。

#### 入口与界面

- 入口：设置 → 控制（Controls）→ 操作（Actions）子标签页，页面顶部偏左。
- 新建：点左上角 "Create New Agent Profile" 按钮 → 弹出全部特工列表 → 选择特工 → 进入该特工的键位编辑页，改动自动保存。
- 切换：建好档案后，控制页左侧出现档案标签列表，位于默认设置下方；点左侧某个特工的标签即切换到该特工的键位编辑页；点“默认（Default）”标签回到默认键位页。另有搜索框可搜索档案（位置与中文名待核实）。
- 国服中文界面文字本次未找到任何中文来源，全部待核实：新建按钮、默认档案标签名、删除/复制/还原/搜索等按钮文字，须以国服客户端实拍逐字确认，v4 代码与界面不得直接采用直译。

#### 特工档案下的行名变化（识别要点）

- 在特工档案页里，技能行不再显示通用名“技能 1 / 技能 2 / 技能 3 / 终极技能”，而是显示该特工专属技能名（如捷特档案：云爆 Cloudburst、刀阵 Blade Storm）。其余行（移动、武器、互动、沟通、界面）行名不变。
- v4 识别时必须先确认当前档案，再按该特工的技能名映射行，不能只按“技能 1/2/3”硬匹配。各特工技能名对照须逐特工（约 29 名 × 4 技能）以游戏内截图核对，本文不列对照表。

#### 哪些设置按档案存、哪些不按

| 设置类别 | 是否按特工档案独立存储 |
|---|---|
| 键位（控制页全部行：技能、移动、武器、装备、互动、沟通、界面） | 是，按档案独立。改 A 特工的技能键不影响 B 特工，也不影响默认档案 |
| 灵敏度（通用 → 鼠标） | 否，全局统一 |
| 准星（准星页全部设置） | 否，全局统一（准星有自己独立的档案系统，上限 15 个，仅本地存储，与特工档案无关） |
| 视频 / 音频 | 否，全局统一 |

#### 新建档案的初始状态（有冲突，待实机判定）

- 说法 A（较可信）：新建时档案初始键位就是创建那一刻的默认键位快照，之后改默认不再同步。依据：Riot 还原规则 "Reverting will reset the keybind to what it was when the profile was created"。
- 说法 B（较弱）：新建档案是空白/须手动点“复制默认键位”才有内容。依据：Riot 补丁说明单列“copy your default keybindings to a single profile or all profiles at once”作为独立功能。
- v4 在新建档案流程上不得假定任一说法：新建后必须回读校验新建档案的每一行键位，不得假定它等于默认。

#### 档案管理操作（Riot 3.12 补丁说明原文）

| 操作 | 英文原文 |
|---|---|
| 新建 | create keybind profiles for each Agent |
| 删除 | delete keybind profiles（删除后该特工恢复使用默认键位） |
| 搜索 | search for keybind profiles |
| 复制默认键位到单个档案 | copy your default keybindings to a single profile |
| 复制默认键位到全部档案 | copy your default keybindings to all profiles at once |
| 冲突提示 | 改键冲突时，界面会显示该键还被绑到哪些项上 |
| 单项还原 | revert individual changes；还原恢复到该档案创建时的键位，不是恢复到 Riot 出厂默认 |

#### 存储位置（第三方结论，多源一致，非 Riot 官方原文）

- 键位（含特工档案）：Riot 账号云端同步（主）+ 本地 %LOCALAPPDATA%\VALORANT\Saved\Config\<账号文件夹>\WindowsClient\ 下的键位文件及 BackupKeybinds 备份文件。v4 只读参考，不得直接改写该文件（Riot 未公开格式，且 Vanguard 环境下改本地配置有风险；以游戏内识别 + 游戏内操作为准）。
- 准星档案、视频/显示设置：仅本地，不跟随账号换电脑。
- 换号：特工档案跟随账号，不是电脑；新号看不到旧号的档案。v4 换号后须重新识别当前账号的档案列表，不得沿用旧号档案数据。

#### v4 处理规则

1. 识别前必须先确认当前档案：控制页左侧档案标签列表中高亮的是当前档案；不得假定当前是默认档案。
2. 按档案分别读键位：数据结构以（档案 → 行 → 键位）组织，不得用一张全局键位表覆盖所有档案。
3. 应用时按档案走：要改某特工的键，先在游戏内切到该特工档案，再改对应行；切档案前校验当前档案名，名不对不上，绝不跨档案套用；应用完逐档案报告。
4. v4 不提供删除档案、"Reset Controls to Default"（作用范围待核实：只重置当前档案还是全部档案）、一键还原档案功能；均由用户在游戏内手动操作。
5. 改键后若游戏内弹出冲突提示（某键已绑到其他项），v4 须把冲突原文报给用户，由用户决定，不得擅自解绑其他项。
6. 跨档案一致性提醒：移动、武器、换弹、互动、语音等非技能键，setup.gg 建议各档案保持一致；v4 在应用某特工档案时，如发现其移动/武器键与默认档案不一致，应向用户提示（仅提示，不自动改）。
7. 准星档案不要与特工档案混淆：两者是完全独立的两套档案系统（准星档案在准星页、上限 15 个、仅本地存储；特工档案在控制页、每特工 1 个、跟随账号）。v4 的界面与数据结构须分开。
