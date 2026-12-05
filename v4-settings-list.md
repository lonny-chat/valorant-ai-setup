# 无畏契约设置完整清单 v4.1（国服 / 中文客户端）

- 生成日期：2026-12-05（v4.1 逐字校对版）
- 基线版本：PC 端 Patch 11.06（2025-09）至 Patch 13.06 / 13.08 / 13.10
- 来源：三份分项调研交叉核对（`research-controls.md`、`research-crosshair-video-audio.md`、`research-general-ui.md`）+ v4.1 用户 40 张国服实拍逐字校对（见文末第十一节）
- **共计 298 项**（通用 33、控制 82、准星 45、视频 55、音频 32、观战 51；K59–K69 与 K94–K113 属观战-控制子页，ID 仍以 K 开头）
- v3.1 只有 84 项；v4 234 项（新增 150 项）；**v4.1 298 项**（改名 100+ 处、新增 66 项、删除 C23/C34）
- 状态说明：
  - **已核实（实拍）**：中文名以用户 2026-12-05 的 40 张国服实拍逐字确认为准
  - **已核实**：中文名有中文来源逐字佐证（游民星空职业选手设置页、虎扑等），或第二来源复核一致
  - **待核实**：未在用户实拍里出现，中文名暂无逐字对应的国服游戏内文字，须以国服客户端实机截图逐项打勾；代码里照常收录（识别不到就保持“未知”，绝不写默认值），不影响使用
- 顶层标签页顺序（游戏内实际顺序）：通用 → 控制 → 准星 → 视频 → 音频 → 观战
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

## 四、视频（Video）— 55 项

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
- **总计 298 项**（通用 33、控制 82、准星 45、视频 55、音频 32、观战 51；K59–K69 与 K94–K113 属观战-控制子页，ID 仍以 K 开头）。v4 234 项 → 改名 100+ 处、**新增 66 项**、删除 2 项。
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

**视频（cn-24 + RET2 画面重拍）**：V06 限制帧率（使用电池时）→**使用电池时限制FPS**；V07 使用电池时最大帧率→**使用电池时FPS上限**；V08 限制帧率（菜单中）→**限制菜单FPS**；V09 菜单中最大帧率→**菜单FPS上限**；V10 限制帧率（后台）→**后台运行时限制FPS**；V11 后台最大帧率→**后台运行时FPS上限**；V12 限制帧率（始终）→**总是限制帧率**；V13 始终最大帧率→**始终最高FPS**；V28 泛光→**泛光质量**；V32 服务器 tick 率→**服务器刷新率**；V34 CPU 帧时间→**CPU（游戏）时间**；V35 GPU 帧时间→**CPU（渲染）时间**；V38 网络往返时间抖动→**网络往返抖动**。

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
- **子标签修正**：控制 操作/装备/**界面/沟通**（v4 顺序错）；视频 **通用**/图形质量/**数据**（v4 误写 常规/统计）；音频 音效/语音聊天/**语音**（v4 误写 语音播报）；新增观战子标签 通用/控制、准星子标签 通用/主要/开镜瞄准/狙击瞄准镜。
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
