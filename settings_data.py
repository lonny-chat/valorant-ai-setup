"""v4 设置项数据：由 v4-settings-list.md 生成 + 人工补充的别名/选项/量程。
生成方式：解析清单文档的表格，勿手改行；补充表在文件下半部分。
总计 298 项（按标签页：通用 33、控制 82、准星 45、画面 55、音频 32、观战 51；
K59–K69 与 K94–K113 属观战-控制子页，ID 仍以 K 开头）。
v4.1（2026-12-05）：按用户 40 张国服实拍逐字校对——改名 100+ 处、新增 66 项、
删除 C23/C34（链条图标不存在）；子标签按实拍修正（画面 通用/图形质量/数据，
音频 音效/语音聊天/语音，控制 操作/装备/界面/沟通）；V01 显示模式永不应用（见文件末）。
2026-12-05 第二轮调研修正：删除 V16（与 G02 同项，游戏内只有一处）；
删除 A22（Riot 官方 2026-05-25 语音排障指南：团队语音仅按键说话，无此项）。
"""

TAB_ORDER = ["通用", "控制", "准星", "画面", "音频", "观战"]
CONTROL_SUBTABS = ["操作", "装备", "界面", "沟通"]  # 实拍顺序：操作/装备/界面/沟通（v4 写错成操作/装备/沟通/界面）
SPECTATE_SUBTABS = ["通用", "控制"]  # 观战页两个子标签（v4.1 新增：S 项在通用，K59+ 项在控制）
CROSSHAIR_SUBTABS = ["通用", "主要", "开镜瞄准", "狙击瞄准镜"]  # 准星页四个子标签（v4.1 新增）
VIDEO_SUBTABS = ["通用", "图形质量", "数据"]  # v4 误写“常规/统计”，实拍为 通用/图形质量/数据
AUDIO_SUBTABS = ["音效", "语音聊天", "语音"]  # v4 误写第三子标签“语音播报”，实拍为“语音”

# (id, tab, subtab, section, name_cn, name_en, kind)
# kind: key=键位 slider=滑杆/数字 toggle=开关 choice=下拉 action=按钮入口 mirror=镜像集合
SETTINGS_DEF = [
    ('G01', '通用', '', '辅助功能', '文本语言', 'Text Language', 'choice'),
    ('G02', '通用', '', '辅助功能', '敌人高亮色', 'Enemy Highlight Color', 'choice'),
    ('G03', '通用', '', '鼠标', '灵敏度', 'Sensitivity: Aim', 'slider'),
    ('G04', '通用', '', '鼠标', '狙击开镜灵敏度倍数', 'Scoped Sensitivity Multiplier', 'slider'),
    ('G05', '通用', '', '鼠标', '开镜灵敏度倍数', 'ADS Sensitivity Multiplier', 'slider'),
    ('G06', '通用', '', '鼠标', '反转鼠标', 'Invert Mouse', 'toggle'),
    ('G07', '通用', '', '地图', '旋转', 'Rotate', 'choice'),
    ('G08', '通用', '', '地图', '固定方位', 'Fixed Orientation', 'choice'),
    ('G09', '通用', '', '地图', '小地图尺寸', 'Minimap Size', 'slider'),
    ('G10', '通用', '', '地图', '小地图缩放', 'Minimap Zoom', 'slider'),
    ('G11', '通用', '', '地图', '保持玩家居中', 'Keep Player Centered', 'toggle'),
    ('G12', '通用', '', '地图', '小地图视野范围', 'Minimap Vision Cones', 'toggle'),
    ('G13', '通用', '', '地图', '显示地图区域名称', 'Show Map Region Names', 'choice'),
    ('G14', '通用', '', '隐私', '对房间外的玩家隐藏我的玩家昵称', 'Hide My Riot ID from Players Outside My Party', 'toggle'),
    ('G15', '通用', '', '隐私', '房间以外的玩家使用英雄名称', 'Use Generic Names for Players Outside My Party', 'toggle'),
    ('G16', '通用', '', '隐私', '自动拒绝好友请求', 'Auto-Reject Friend Requests', 'toggle'),
    ('G17', '通用', '', '隐私', '仅允许好友发送游戏内组队邀请', 'Only Allow In-Game Party Requests from Friends', 'toggle'),
    ('G18', '通用', '', '用户界面', '显示新手提示', 'Show New Player Tips', 'toggle'),
    ('G19', '通用', '', '用户界面', '第一人称惯用手', 'First Person Handedness', 'choice'),
    ('G20', '通用', '', '用户界面', '隐藏游戏内用户界面', 'Hide User Interface In Game', 'toggle'),
    ('G21', '通用', '', '用户界面', '总是显示物品栏', 'Always Show Inventory', 'toggle'),
    ('G22', '通用', '', '用户界面', '玩家装备总是可见', 'Player Loadouts Always Visible', 'toggle'),
    ('G23', '通用', '', '用户界面', '循环切换上/下个武器', 'Cycle to Next/Prev Weapon Wraps Inventory', 'toggle'),
    ('G24', '通用', '', '用户界面', '循环切换上/下个武器（含爆能器）', 'Cycle to Next/Prev Weapon Includes Spike', 'toggle'),
    ('G25', '通用', '', '用户界面', '不稳定提示（网络等）', 'Instability Indicators', 'toggle'),
    ('G26', '通用', '', '用户界面', '显示弹道', 'Show Bullet Tracers', 'toggle'),
    ('G27', '通用', '', '用户界面', '显示观战者数量', 'Show Spectator Count', 'toggle'),
    ('G28', '通用', '', '用户界面', '隐藏轮廓和菲涅尔效果', 'Hide Outlines and Fresnel', 'toggle'),
    ('G29', '通用', '', '内容过滤', '显示成熟内容', 'Show Mature Content', 'toggle'),
    ('G30', '通用', '', '内容过滤', '显示尸体', 'Show Corpses', 'toggle'),
    ('G31', '通用', '', '内容过滤', '显示血液', 'Show Blood', 'toggle'),
    ('G32', '通用', '', '网络', '网络缓冲', 'Network Buffering', 'choice'),
    ('G33', '通用', '', '隐私', '已屏蔽玩家', 'Blocked Players', 'action'),
    ('K01', '控制', '操作', '技能', '使用/装备技能 1', 'Use/Equip Ability: 1', 'key'),
    ('K02', '控制', '操作', '技能', '使用/装备技能 2', 'Use/Equip Ability: 2', 'key'),
    ('K03', '控制', '操作', '技能', '使用/装备技能 3', 'Use/Equip Ability: 3', 'key'),
    ('K04', '控制', '操作', '技能', '使用/装备技能：终极技能', 'Use/Equip Ability: Ultimate', 'key'),
    ('K05', '控制', '操作', '移动', '前进', 'Forward', 'key'),
    ('K06', '控制', '操作', '移动', '后退', 'Back', 'key'),
    ('K07', '控制', '操作', '移动', '向左平移', 'Strafe Left', 'key'),
    ('K08', '控制', '操作', '移动', '向右平移', 'Strafe Right', 'key'),
    ('K09', '控制', '操作', '移动', '默认移动模式', 'Default Movement Mode', 'choice'),
    ('K10', '控制', '操作', '移动', '步行', 'Walk', 'key'),
    ('K11', '控制', '操作', '移动', '切换行走', 'Toggle Walk', 'toggle'),
    ('K12', '控制', '操作', '移动', '跳跃', 'Jump', 'key'),
    ('K13', '控制', '操作', '移动', '蹲伏（按住）', 'Crouch', 'key'),
    ('K14', '控制', '操作', '移动', '短按切换蹲伏', 'Toggle Crouch', 'toggle'),
    ('K15', '控制', '操作', '移动', '向上飞', 'Fly Up', 'key'),
    ('K16', '控制', '操作', '移动', '向下飞', 'Fly Down', 'key'),
    ('K17', '控制', '操作', '自定义游戏移动', '切换秘技：幽灵模式', 'Toggle Cheat: Ghost', 'key'),
    ('K18', '控制', '装备', '武器', '射击', 'Fire', 'key'),
    ('K19', '控制', '装备', '武器', '辅助射击', 'Alternate Fire', 'key'),
    ('K70', '控制', '装备', '武器', '切换变焦倍率', 'Toggle Zoom Level', 'key'),
    ('K20', '控制', '装备', '武器', '开镜瞄准', 'Aim Down Sights', 'choice'),
    ('K21', '控制', '装备', '武器', '狙击枪瞄准', 'Sniper Rifle Aim', 'choice'),
    ('K22', '控制', '装备', '武器', '狙击变焦', 'Operator Zoom', 'choice'),
    ('K23', '控制', '装备', '武器', '狙击变焦（按住）', 'Operator Zoom (Hold)', 'choice'),
    ('K24', '控制', '装备', '武器', '自动重新开镜', 'Auto Re-enter Scope', 'toggle'),
    ('K25', '控制', '装备', '武器', '换弹', 'Reload', 'key'),
    ('K26', '控制', '装备', '装备', '装备主要武器', 'Equip Primary Weapon', 'key'),
    ('K27', '控制', '装备', '装备', '装备次要武器', 'Equip Secondary Weapon', 'key'),
    ('K28', '控制', '装备', '装备', '装备近战武器', 'Equip Melee Weapon', 'key'),
    ('K29', '控制', '装备', '装备', '装备爆能器', 'Equip Spike', 'key'),
    ('K30', '控制', '装备', '装备', '切换至下个武器', 'Cycle to Next Weapon', 'key'),
    ('K31', '控制', '装备', '装备', '切换至上个武器', 'Cycle to Previous Weapon', 'key'),
    ('K32', '控制', '装备', '装备', '装备最近使用武器', 'Equip Last Used Item', 'key'),
    ('K33', '控制', '装备', '装备', '丢弃装备的物品', 'Drop Equipped Item', 'key'),
    ('K34', '控制', '装备', '装备', '自动装备优先武器', 'Auto-Equip Prioritizes', 'choice'),
    ('K71', '控制', '装备', '装备', '自动装备跳过近战武器', 'Auto-Equip Skips Melee Weapon', 'toggle'),
    ('K35', '控制', '装备', '互动', '查看', 'Inspect', 'key'),
    ('K36', '控制', '装备', '互动', '使用物品（按住）', 'Use Object', 'key'),
    ('K37', '控制', '装备', '互动', '使用爆能器（安放或拆除）', 'Use Spike (Plant or Defuse)', 'key'),
    ('K38', '控制', '装备', '互动', '使用物品（点击）/打开个性表达轮盘（按住）', 'Use Item (Tap) / Open Expression Wheel (Hold)', 'key'),
    ('K39', '控制', '装备', '互动', '打开个性表达轮盘（按住）', 'Expression Wheel Open on Hold', 'toggle'),
    ('K72', '控制', '装备', '互动', '个性表达轮盘延迟（毫秒）', 'Expression Wheel Hold Delay (ms)', 'slider'),
    ('K73', '控制', '装备', '互动', '打开个性表达轮盘', 'Open Expression Wheel', 'key'),
    ('K40', '控制', '沟通', '沟通', '房间语音按住发言键', 'Party Voice Push to Talk', 'key'),
    ('K41', '控制', '沟通', '沟通', '队伍语音按住发言键', 'Team Voice Push to Talk', 'key'),
    ('K74', '控制', '沟通', '沟通', '房间语音回合静音键', 'Party Voice Round Mute Key', 'key'),
    ('K75', '控制', '沟通', '沟通', '队伍语音回合静音键', 'Team Voice Round Mute Key', 'key'),
    ('K76', '控制', '沟通', '沟通', '聊天中显示战术呼叫', 'Show Tactical Callouts in Chat', 'toggle'),
    ('K77', '控制', '沟通', '沟通', '不文明语言过滤', 'Profanity Filter', 'toggle'),
    ('K42', '控制', '沟通', '沟通', '信号（点击）/信号轮盘（长按）', 'Ping (Tap) / Ping Wheel (Hold)', 'key'),
    ('K78', '控制', '沟通', '沟通', '信号：小心', 'Ping: Caution', 'key'),
    ('K79', '控制', '沟通', '沟通', '信号：我盯防这里', 'Ping: Watching Here', 'key'),
    ('K80', '控制', '沟通', '沟通', '信号：请求支援', 'Ping: Need Support', 'key'),
    ('K81', '控制', '沟通', '沟通', '信号：听我指令', 'Ping: Follow My Lead', 'key'),
    ('K43', '控制', '沟通', '沟通', '快捷指令菜单目录', 'Radio Command Menu Index', 'key'),
    ('K82', '控制', '沟通', '沟通', '打开战斗快捷指令菜单', 'Open Combat Radio Menu', 'key'),
    ('K83', '控制', '沟通', '沟通', '打开战术快捷指令菜单', 'Open Tactical Radio Menu', 'key'),
    ('K84', '控制', '沟通', '沟通', '打开社交快捷指令菜单', 'Open Social Radio Menu', 'key'),
    ('K85', '控制', '沟通', '沟通', '打开战略快捷指令菜单', 'Open Strategic Radio Menu', 'key'),
    ('K44', '控制', '沟通', '沟通', '快捷指令轮盘目录', 'Radio Command Wheel Index', 'key'),
    ('K86', '控制', '沟通', '沟通', '战斗/战术快捷指令轮盘', 'Combat/Tactical Radio Wheel', 'key'),
    ('K87', '控制', '沟通', '沟通', '社交快捷指令轮盘', 'Social Radio Wheel', 'key'),
    ('K88', '控制', '沟通', '沟通', '战略快捷指令轮盘', 'Strategic Radio Wheel', 'key'),
    ('K45', '控制', '沟通', '沟通', '打开队伍聊天', 'Open Team Chat', 'key'),
    ('K46', '控制', '沟通', '沟通', '打开小队聊天', 'Open Party Chat', 'key'),
    ('K47', '控制', '沟通', '沟通', '打开全体聊天', 'Open All Chat', 'key'),
    ('K48', '控制', '沟通', '沟通', '信号轮盘按住延迟（毫秒）', 'Ping Wheel Hold Delay', 'slider'),
    ('K49', '控制', '界面', '界面', '显示队友装备（按住）', 'Show Teammate Loadouts (Hold)', 'key'),
    ('K50', '控制', '界面', '界面', '战斗记录', 'Combat Report', 'key'),
    ('K51', '控制', '界面', '界面', '技能描述提示', 'Agent Ability Tooltip', 'key'),
    ('K52', '控制', '界面', '界面', '打开军械库（按住）', 'Open Armory', 'key'),
    ('K53', '控制', '界面', '界面', '打开地图（切换）', 'Open Map (Toggle)', 'key'),
    ('K54', '控制', '界面', '界面', '打开地图（按住）', 'Open Map (Hold)', 'key'),
    ('K55', '控制', '界面', '界面', '显示计分板（按住）', 'Show Scoreboard (Hold)', 'key'),
    ('K56', '控制', '界面', '界面', '显示鼠标光标', 'Toggle Mouse Cursor', 'key'),
    ('K89', '控制', '界面', '界面', '启用实时诊断', 'Enable Live Diagnostics', 'toggle'),
    ('K90', '控制', '界面', '界面', '转储诊断数据', 'Dump Diagnostic Data', 'key'),
    ('K57', '控制', '界面', '界面', '投票选项 1', 'Vote Option 1', 'key'),
    ('K58', '控制', '界面', '界面', '投票选项 2', 'Vote Option 2', 'key'),
    ('K91', '控制', '界面', '界面', '投票选项 3', 'Vote Option 3', 'key'),
    ('K92', '控制', '界面', '界面', '投票选项 4', 'Vote Option 4', 'key'),
    ('K93', '控制', '界面', '回放选项', '添加书签', 'Add Bookmark', 'key'),
    ('K59', '观战', '控制', '观战者', '切换自由摄像头', 'Toggle Free Camera', 'key'),
    ('K60', '观战', '控制', '观战者', '切换玩家装备可见性', 'Toggle Player Loadout Visibility', 'key'),
    ('K61', '观战', '控制', '观战者', '切换小地图', 'Toggle Minimap', 'key'),
    ('K62', '观战', '控制', '观战者', '切换瞄准线', 'Toggle Crosshair Lines', 'key'),
    ('K63', '观战', '控制', '观战者', '跟随投射物', 'Follow Projectile', 'key'),
    ('K64', '观战', '控制', '观战者', '所有轮廓', 'All Outlines', 'key'),
    ('K65', '观战', '控制', '观战者', '队友轮廓', 'Teammate Outlines', 'key'),
    ('K66', '观战', '控制', '观战者', '敌人轮廓', 'Enemy Outlines', 'key'),
    ('K67', '观战', '控制', '观战者', '无轮廓', 'No Outlines', 'key'),
    ('K68', '观战', '控制', '观战者', '观察玩家 1', 'Observe Player 1', 'key'),
    ('K69', '观战', '控制', '观战者', '观察玩家 2', 'Observe Player 2', 'key'),
    ('K94', '观战', '控制', '观战者', '观察玩家 3', 'Observe Player 3', 'key'),
    ('K95', '观战', '控制', '观战者', '观察玩家 4', 'Observe Player 4', 'key'),
    ('K96', '观战', '控制', '观战者', '观察玩家 5', 'Observe Player 5', 'key'),
    ('K97', '观战', '控制', '观战者', '观察玩家 6', 'Observe Player 6', 'key'),
    ('K98', '观战', '控制', '观战者', '观察玩家 7', 'Observe Player 7', 'key'),
    ('K99', '观战', '控制', '观战者', '观察玩家 8', 'Observe Player 8', 'key'),
    ('K100', '观战', '控制', '观战者', '观察玩家 9', 'Observe Player 9', 'key'),
    ('K101', '观战', '控制', '观战者', '观察玩家 10', 'Observe Player 10', 'key'),
    ('K102', '观战', '控制', '观战者', '上飞（自由镜头）', 'Fly Up (Free Camera)', 'key'),
    ('K103', '观战', '控制', '观战者', '下飞（自由镜头）', 'Fly Down (Free Camera)', 'key'),
    ('K104', '观战', '控制', '观战者', '右摇杆对角延伸', 'Right Stick Diagonal Extension', 'toggle'),
    ('K105', '观战', '控制', '观战者', '右摇杆反转Y轴', 'Right Stick Invert Y-Axis', 'toggle'),
    ('K106', '观战', '控制', '观战者', '循环切换预设自由镜头位置', 'Cycle Preset Free Camera Positions', 'key'),
    ('K107', '观战', '控制', '观战者', '按住以通过自由镜头观察玩家', 'Hold to Observe Player Through Free Camera', 'key'),
    ('K108', '观战', '控制', '观战者', '观察下一位玩家（跟随视角）', 'Observe Next Player (Follow View)', 'key'),
    ('K109', '观战', '控制', '观战者', '观察上一位玩家（跟随视角）', 'Observe Previous Player (Follow View)', 'key'),
    ('K110', '观战', '控制', '回放选项', '播放/暂停', 'Play/Pause', 'key'),
    ('K111', '观战', '控制', '回放选项', '后退5秒', 'Rewind 5 Seconds', 'key'),
    ('K112', '观战', '控制', '回放选项', '前进5秒', 'Forward 5 Seconds', 'key'),
    ('K113', '观战', '控制', '回放选项', '切换回放界面', 'Toggle Replay Interface', 'key'),
    ('C01', '准星', '通用', '准星配置文件', '准星配置文件', 'Crosshair Profile', 'choice'),
    ('C02', '准星', '通用', '准星配置文件', '导入配置文件代码', 'Import Profile Code', 'action'),
    ('C03', '准星', '通用', '准星配置文件', '导出 / 复制配置文件代码', 'Export Profile Code', 'action'),
    ('C04', '准星', '通用', '准星配置文件', '删除配置文件', 'Delete Profile', 'action'),
    ('C05', '准星', '通用', '通用', '使用高级选项', 'Use Advanced Options', 'toggle'),
    ('C06', '准星', '通用', '通用', '显示被观看的玩家的准星', "Show Spectated Player's Crosshair", 'toggle'),
    ('C07', '准星', '通用', '通用', '准星随着射击误差渐隐', 'Fade Crosshair With Firing Error', 'toggle'),
    ('C08', '准星', '主要', '通用', '使用我的主要准星覆盖所有主要准星', 'Override All Primary Crosshairs With My Primary Crosshair', 'toggle'),
    ('C09', '准星', '开镜瞄准', '通用', '开镜使用基础准星', 'Copy Primary Crosshair', 'toggle'),
    ('C47', '准星', '通用', '通用', '禁用准星', 'Disable Crosshair', 'toggle'),
    ('C10', '准星', '主要', '主准星', '准星颜色', 'Crosshair Color', 'choice'),
    ('C11', '准星', '主要', '主准星', '自定义颜色', 'Custom Color', 'slider'),
    ('C12', '准星', '主要', '主准星', '轮廓', 'Outlines', 'toggle'),
    ('C13', '准星', '主要', '主准星', '轮廓不透明度', 'Outline Opacity', 'slider'),
    ('C14', '准星', '主要', '主准星', '轮廓厚度', 'Outline Thickness', 'slider'),
    ('C15', '准星', '主要', '主准星', '中心点', 'Center Dot', 'toggle'),
    ('C16', '准星', '主要', '主准星', '中心点不透明度', 'Center Dot Opacity', 'slider'),
    ('C17', '准星', '主要', '主准星', '中心点厚度', 'Center Dot Thickness', 'slider'),
    ('C18', '准星', '主要', '主准星', '用准星偏移代替射击误差偏移', 'Override Firing Error Offset With Crosshair Offset', 'toggle'),
    ('C19', '准星', '主要', '主准星 / 内线', '显示内线', 'Show Inner Lines', 'toggle'),
    ('C20', '准星', '主要', '主准星 / 内线', '内线不透明度', 'Inner Line Opacity', 'slider'),
    ('C21', '准星', '主要', '主准星 / 内线', '内线长度', 'Inner Line Length', 'slider'),
    ('C22', '准星', '主要', '主准星 / 内线', '允许垂直缩放', 'Inner Line Vertical Length', 'choice'),
    ('C24', '准星', '主要', '主准星 / 内线', '内线厚度', 'Inner Line Thickness', 'slider'),
    ('C25', '准星', '主要', '主准星 / 内线', '内线偏移', 'Inner Line Offset', 'slider'),
    ('C26', '准星', '主要', '主准星 / 内线', '内线移动误差', 'Inner Line Movement Error', 'toggle'),
    ('C27', '准星', '主要', '主准星 / 内线', '内线移动误差倍数', 'Inner Line Movement Error Multiplier', 'slider'),
    ('C28', '准星', '主要', '主准星 / 内线', '内线射击误差', 'Inner Line Firing Error', 'toggle'),
    ('C29', '准星', '主要', '主准星 / 内线', '内线射击误差倍数', 'Inner Line Firing Error Multiplier', 'slider'),
    ('C30', '准星', '主要', '主准星 / 外线', '显示外线', 'Show Outer Lines', 'toggle'),
    ('C31', '准星', '主要', '主准星 / 外线', '外线不透明度', 'Outer Line Opacity', 'slider'),
    ('C32', '准星', '主要', '主准星 / 外线', '外线长度', 'Outer Line Length', 'slider'),
    ('C33', '准星', '主要', '主准星 / 外线', '允许垂直缩放', 'Outer Line Vertical Length', 'choice'),
    ('C35', '准星', '主要', '主准星 / 外线', '外线厚度', 'Outer Line Thickness', 'slider'),
    ('C36', '准星', '主要', '主准星 / 外线', '外线偏移', 'Outer Line Offset', 'slider'),
    ('C37', '准星', '主要', '主准星 / 外线', '外线移动误差', 'Outer Line Movement Error', 'toggle'),
    ('C38', '准星', '主要', '主准星 / 外线', '外线移动误差倍数', 'Outer Line Movement Error Multiplier', 'slider'),
    ('C39', '准星', '主要', '主准星 / 外线', '外线射击误差', 'Outer Line Firing Error', 'toggle'),
    ('C40', '准星', '主要', '主准星 / 外线', '外线射击误差倍数', 'Outer Line Firing Error Multiplier', 'slider'),
    ('C41', '准星', '开镜瞄准', '瞄准（ADS）', '瞄准准星（镜像集合）', 'Aim Down Sights Crosshair', 'mirror'),
    ('C42', '准星', '狙击瞄准镜', '狙击镜', '中心点', 'Sniper Scope Center Dot', 'toggle'),
    ('C43', '准星', '狙击瞄准镜', '狙击镜', '中心点颜色', 'Sniper Scope Center Dot Color', 'choice'),
    ('C44', '准星', '狙击瞄准镜', '狙击镜', '自定义颜色', 'Sniper Scope Center Dot Custom Color', 'slider'),
    ('C45', '准星', '狙击瞄准镜', '狙击镜', '中心点厚度', 'Sniper Scope Center Dot Thickness', 'slider'),
    ('C46', '准星', '狙击瞄准镜', '狙击镜', '中心点不透明度', 'Sniper Scope Center Dot Opacity', 'slider'),
    ('V01', '画面', '通用', '通用', '显示模式', 'Display Mode', 'choice'),
    ('V02', '画面', '通用', '通用', '分辨率', 'Resolution', 'choice'),
    ('V03', '画面', '通用', '通用', '显示器', 'Monitor', 'choice'),
    ('V04', '画面', '通用', '通用', '宽高比', 'Aspect Ratio', 'choice'),
    ('V05', '画面', '通用', '通用', '拉伸模式', 'Aspect Ratio Method', 'choice'),
    ('V06', '画面', '通用', '通用', '使用电池时限制FPS', 'Limit FPS on Battery', 'toggle'),
    ('V07', '画面', '通用', '通用', '使用电池时FPS上限', 'Max FPS on Battery', 'slider'),
    ('V08', '画面', '通用', '通用', '限制菜单FPS', 'Limit FPS in Menus', 'toggle'),
    ('V09', '画面', '通用', '通用', '菜单FPS上限', 'Max FPS in Menus', 'slider'),
    ('V10', '画面', '通用', '通用', '后台运行时限制FPS', 'Limit FPS in Background', 'toggle'),
    ('V11', '画面', '通用', '通用', '后台运行时FPS上限', 'Max FPS in Background', 'slider'),
    ('V12', '画面', '通用', '通用', '总是限制帧率', 'Limit FPS Always', 'toggle'),
    ('V13', '画面', '通用', '通用', '始终最高FPS', 'Max FPS Always', 'slider'),
    ('V14', '画面', '通用', '通用', 'NVIDIA Reflex 低延迟', 'NVIDIA Reflex Low Latency', 'choice'),
    ('V15', '画面', '通用', '通用', 'AMD Anti-Lag 2', 'AMD Anti-Lag 2', 'toggle'),
    ('V17', '画面', '图形质量', '图形质量', '多线程渲染', 'Multithreaded Rendering', 'toggle'),
    ('V18', '画面', '图形质量', '图形质量', '材质质量', 'Material Quality', 'choice'),
    ('V19', '画面', '图形质量', '图形质量', '纹理质量', 'Texture Quality', 'choice'),
    ('V20', '画面', '图形质量', '图形质量', '细节质量', 'Detail Quality', 'choice'),
    ('V21', '画面', '图形质量', '图形质量', '界面质量', 'UI Quality', 'choice'),
    ('V22', '画面', '图形质量', '图形质量', '渐晕', 'Vignette', 'toggle'),
    ('V23', '画面', '图形质量', '图形质量', '垂直同步', 'V-Sync', 'toggle'),
    ('V24', '画面', '图形质量', '图形质量', '抗锯齿', 'Anti-Aliasing', 'choice'),
    ('V25', '画面', '图形质量', '图形质量', '各向异性过滤', 'Anisotropic Filtering', 'choice'),
    ('V26', '画面', '图形质量', '图形质量', '提高清晰度', 'Improve Clarity', 'toggle'),
    ('V27', '画面', '图形质量', '图形质量', '实验性锐化', 'Experimental Sharpening', 'toggle'),
    ('V28', '画面', '图形质量', '图形质量', '泛光质量', 'Bloom', 'toggle'),
    ('V29', '画面', '图形质量', '图形质量', '失真', 'Distortion', 'toggle'),
    ('V30', '画面', '图形质量', '图形质量', '投射阴影', 'Cast Shadows', 'toggle'),
    ('V47', '画面', '数据', '数据', '所选预设', 'Selected Preset', 'choice'),
    ('V48', '画面', '数据', '数据', '数据信息可见度等级', 'Data Visibility Level', 'choice'),
    ('V31', '画面', '数据', '数据', '客户端 FPS', 'Client FPS', 'choice'),
    ('V32', '画面', '数据', '数据', '服务器刷新率', 'Server Tick Rate', 'choice'),
    ('V33', '画面', '数据', '数据', '总帧时间', 'Total Frame Time', 'choice'),
    ('V34', '画面', '数据', '数据', 'CPU（游戏）时间', 'CPU Frame Time', 'choice'),
    ('V35', '画面', '数据', '数据', 'CPU（渲染）时间', 'GPU Frame Time', 'choice'),
    ('V41', '画面', '数据', '数据', 'CPU（RHI）时间', 'CPU (RHI) Time', 'choice'),
    ('V42', '画面', '数据', '数据', '闲置时间', 'Idle Time', 'choice'),
    ('V43', '画面', '数据', '数据', '已用物理内存', 'Used Physical Memory', 'choice'),
    ('V44', '画面', '数据', '数据', 'CPU等待显卡时间', 'CPU Wait for GPU Time', 'choice'),
    ('V45', '画面', '数据', '数据', '可用物理内存', 'Available Physical Memory', 'choice'),
    ('V46', '画面', '数据', '数据', '输入延迟', 'Input Latency', 'choice'),
    ('V36', '画面', '数据', '数据', '网络往返时间', 'Network RTT', 'choice'),
    ('V37', '画面', '数据', '数据', '网络往返时间 + 处理延迟', 'Network RTT + Processing Delays', 'choice'),
    ('V38', '画面', '数据', '数据', '网络往返抖动', 'Network RTT Jitter', 'choice'),
    ('V39', '画面', '数据', '数据', '丢包', 'Packet Loss', 'choice'),
    ('V40', '画面', '数据', '数据', '网络往返时间平均值 / 最大值', 'Network RTT Avg / Max', 'choice'),
    ('V49', '画面', '数据', '游戏数据', '传入丢包', 'Incoming Packet Loss', 'choice'),
    ('V50', '画面', '数据', '游戏数据', '传出丢包', 'Outgoing Packet Loss', 'choice'),
    ('V51', '画面', '数据', '游戏数据', '丢包（总共）', 'Packet Loss (Total)', 'choice'),
    ('V52', '画面', '数据', '游戏数据', '收包速率', 'Packets Received Rate', 'choice'),
    ('V53', '画面', '数据', '游戏数据', '发包速率', 'Packets Sent Rate', 'choice'),
    ('V54', '画面', '数据', '游戏数据', '已上传数据', 'Data Uploaded', 'choice'),
    ('V55', '画面', '数据', '游戏数据', '传出包大小', 'Outgoing Packet Size', 'choice'),
    ('V56', '画面', '数据', '游戏数据', '射击误差', 'Firing Error', 'choice'),
    ('A01', '音频', '音效', '音效', '主音量', 'Master Volume', 'slider'),
    ('A02', '音频', '音效', '音效', '音效', 'Sound Effects Volume', 'slider'),
    ('A03', '音频', '音效', '音效', '语音', 'Voice-over Volume', 'slider'),
    ('A04', '音频', '音效', '音效', '英雄ID预览', 'Video Volume', 'slider'),
    ('A30', '音频', '音效', '音效', '商店视频', 'Store Video', 'slider'),
    ('A05', '音频', '音效', '音效', '全部音乐总音量', 'All Music Master Volume', 'slider'),
    ('A06', '音频', '音效', '音效', '菜单和大厅音乐音量', 'Menu and Lobby Music Volume', 'slider'),
    ('A07', '音频', '音效', '音效', '英雄选择音乐音量', 'Agent Select Music Volume', 'slider'),
    ('A08', '音频', '音效', '音效', '玩家发言时调低音乐音量', 'VOIP Ducks Music', 'toggle'),
    ('A09', '音频', '音效', '音效', '当切出游戏窗口时将音乐静音', 'Mute Music When Game Window Out Of Focus', 'toggle'),
    ('A10', '音频', '音效', '音效', '扬声器配置', 'Speaker Configuration', 'choice'),
    ('A11', '音频', '音效', '音效', '模拟环绕声（HRTF）', 'Enable HRTF', 'toggle'),
    ('A12', '音频', '语音聊天', '语音聊天', '输出设备', 'Output Device', 'choice'),
    ('A13', '音频', '语音聊天', '语音聊天', '输入设备', 'Input Device', 'choice'),
    ('A14', '音频', '语音聊天', '语音聊天', '接收音量', 'Incoming Volume', 'slider'),
    ('A15', '音频', '语音聊天', '语音聊天', '麦克风音量', 'Mic Volume', 'slider'),
    ('A16', '音频', '语音聊天', '语音聊天', '环回测试', 'Loopback Test', 'toggle'),
    ('A17', '音频', '语音聊天', '语音聊天', '麦克风灵敏度阀值', 'Mic Sensitivity Threshold', 'slider'),
    ('A18', '音频', '语音聊天', '语音聊天', '房间语音聊天', 'Party Voice Chat', 'toggle'),
    ('A19', '音频', '语音聊天', '语音聊天', '自定义游戏期间的房间语音', 'Party Voice During Custom Game', 'toggle'),
    ('A20', '音频', '语音聊天', '语音聊天', '房间语音激活模式', 'Party Voice Activation Mode', 'choice'),
    ('A21', '音频', '语音聊天', '语音聊天', '队伍语音聊天', 'Team Voice Chat', 'toggle'),
    ('A23', '音频', '语音聊天', '语音聊天', '编辑语音聊天按键绑定', 'Edit Voice Chat Key Bindings', 'action'),
    ('A24', '音频', '语音', '语音播报', '游戏', 'Gameplay', 'toggle'),
    ('A25', '音频', '语音', '语音播报', '英雄特色语音', 'Agent Flavor', 'toggle'),
    ('A26', '音频', '语音', '语音播报', '战术呼叫', 'Tactical Callout', 'toggle'),
    ('A31', '音频', '语音', '语音', '自动战术呼叫', 'Automatic Tactical Callout', 'toggle'),
    ('A27', '音频', '语音', '语音播报', '表情', 'Emotes', 'toggle'),
    ('A28', '音频', '语音', '语音播报', '语音播报', 'Announcer', 'toggle'),
    ('A32', '音频', '语音', '语音', '麦宝玩法语音', 'Maibao Gameplay Voice', 'toggle'),
    ('A33', '音频', '语音', '语音', '麦宝特色语音', 'Maibao Flavor Voice', 'toggle'),
    ('A29', '音频', '语音', '语音播报', 'VOIP减弱非战斗语音', 'VOIP Ducks Flavor VO', 'toggle'),
    ('S01', '观战', '通用', '通用观战与回放', '隐藏第一人称手臂（仅限观看者）', 'Hide First Person Arms (Observers Only)', 'toggle'),
    ('S02', '观战', '通用', '通用观战与回放', '观看者可根据队伍看到英雄的惯用手设置', 'Observers See Agent Handedness Based on Team', 'toggle'),
    ('S03', '观战', '通用', '通用观战与回放', '为观看者隐藏观众视角的英雄头像', 'Hide the Spectated Agent Portrait for Observers', 'toggle'),
    ('S04', '观战', '通用', '通用观战与回放', '对观看者显示全屏致盲效果', 'Show Full Screen Blind for Observers', 'toggle'),
    ('S05', '观战', '通用', '通用观战与回放', '在小地图上显示玩家按键绑定', 'Show Player Keybinds on Minimap', 'toggle'),
    ('S06', '观战', '通用', '通用观战与回放', '在超大地图上显示玩家按键绑定', 'Show Player Keybinds on Megamap', 'toggle'),
    ('S07', '观战', '通用', '通用观战与回放', '使用非透明背景全屏超级地图', 'Use Full Screen Megamap with Opaque Background', 'toggle'),
    ('S08', '观战', '通用', '通用观战与回放', '准星使用队伍颜色', 'Use Team Color for Crosshair Color', 'toggle'),
    ('S09', '观战', '通用', '通用观战与回放', '队伍颜色影响观看者HUD界面', 'Team Colors Affect HUD for Observers', 'toggle'),
    ('S10', '观战', '通用', '通用观战与回放', '观看者自由镜头（快速）', 'Observer Free Camera Fast Speed', 'slider'),
    ('S11', '观战', '通用', '通用观战与回放', '观看者自由镜头（慢速）', 'Observer Free Camera Slow Speed', 'slider'),
    ('S12', '观战', '通用', '通用观战与回放', '观看者按下可切换计分板', 'Observer Press To Toggle Scoreboard', 'toggle'),
    ('S13', '观战', '通用', '通用观战与回放', '隐藏轮廓与内发光轮廓', 'Hide Outlines and Fresnel', 'toggle'),
    ('S14', '观战', '通用', '回放界面（仅回放）', '在比赛时间线显示击败与被击败的标记线', 'Show Lines for Kills & Deaths on Match Timeline', 'toggle'),
    ('S15', '观战', '通用', '回放界面（仅回放）', '在比赛时间线显示终极技能使用图标', 'Show Icons for Ultimate Use on Match Timeline', 'toggle'),
    ('S16', '观战', '通用', '回放界面（仅回放）', '在比赛时间线显示书签图标', 'Show Bookmark Icons on Match Timeline', 'toggle'),
    ('S17', '观战', '通用', '回放界面（仅回放）', '显示按钮快捷键', 'Show Button Shortcuts', 'toggle'),
    ('S18', '观战', '通用', '回放界面（仅回放）', '观看阵亡玩家', 'Spectate Dead Players', 'toggle'),
    ('S19', '观战', '通用', '回放界面（仅回放）', '在计分板显示比赛最终统计数据', 'Show Final Match Stats in Scoreboard', 'toggle'),
    ('S20', '观战', '通用', '回放界面（仅回放）', '回放系统玩家出装始终可见', 'Player Loadouts Always Visible In Replays', 'toggle'),
]

BY_ID = {d[0]: d for d in SETTINGS_DEF}
BY_CN = {d[4]: d for d in SETTINGS_DEF}


# ---------------- 人工补充表（别名 / 选项 / 量程 / 键位 / 依赖） ----------------
# 注意：这里只有“选项表”和“量程”，没有任何“默认值”。
# 默认值已被彻底删除——没识别上的项在任何情况下都不写。

# 名称别名：识别时把别名也算作该项（旧写法/简称/英文直译差异）。
# key = 清单中文名，value = 别名列表。
ALIASES = {
    # v4.3：主标签“画面”的旧名兜底——goto_tab 找“画面”找不到时再试“视频”，
    # 兼容可能仍显示“视频”的旧客户端。键是标签名不是项名：_match_words 按
    # 项名 d[4] 查 ALIASES，没有项叫“画面”，所以不影响项名别名逻辑。
    "画面": ["视频"],
    "查看": ["检视武器"],
    "使用物品（按住）": ["使用物件", "使用物品"],
    "信号（点击）/信号轮盘（长按）": ["标记", "信号"],
    "轮廓": ["外框"],
    "显示内线": ["显示内侧线"],
    "显示外线": ["显示外侧线"],
    "固定方位": ["固定朝向"],
    "保持玩家居中": ["让玩家保持在小地图中心"],
    "对房间外的玩家隐藏我的玩家昵称": ["对房间外的玩家隐藏我的名称", "对我方队伍以外的玩家隐藏名称"],
    "房间以外的玩家使用英雄名称": ["对我方队伍以外的玩家使用通用名称"],
    "自动拒绝好友请求": ["自动拒绝好友邀请"],
    "仅允许好友发送游戏内组队邀请": ["仅允许好友发送组队邀请"],
    "开镜灵敏度倍数": ["机瞄灵敏度倍数", "ADS 灵敏度倍数"],
    "狙击开镜灵敏度倍数": ["开镜灵敏度倍率"],  # G04 旧名（老客户端/hupu 旧截图）
    "旋转": ["跟随玩家旋转地图"],
    "灵敏度": ["瞄准灵敏度"],
    "主音量": ["总音量（主音量）", "总音量"],
    "操作": ["移动"],  # 控制第一子标签：中文研究称“操作”，英文实拍显示 MOVEMENT
    # ---- v4.1：改名项的旧名保留为别名（旧名即别名，识别旧截图/旧叫法仍能命中）----
    "敌人高亮色": ["敌军显示颜色"],
    "显示新手提示": ["显示新手玩家提示"],
    "隐藏游戏内用户界面": ["在游戏中隐藏用户界面"],
    "总是显示物品栏": ["始终显示物品栏"],
    "玩家装备总是可见": ["始终显示玩家装备"],
    "循环切换上/下个武器": ["切换至上一/下一武器时循环物品栏"],
    "循环切换上/下个武器（含爆能器）": ["切换武器时包含爆能器"],
    "不稳定提示（网络等）": ["不稳定状态指示器"],
    "切换行走": ["切换步行"],
    "蹲伏（按住）": ["蹲伏"],
    "短按切换蹲伏": ["切换蹲伏"],
    "切换秘技：幽灵模式": ["切换作弊：幽灵"],
    "开镜瞄准": ["瞄准"],
    "狙击变焦": ["切换瞄准镜倍率"],
    "狙击变焦（按住）": ["按住切换瞄准镜倍率"],
    "自动重新开镜": ["自动重新进入瞄准镜"],
    "切换至下个武器": ["切换至下一件武器"],
    "切换至上个武器": ["切换至上一件武器"],
    "自动装备优先武器": ["自动装备优先级"],
    "使用物品（点击）/打开个性表达轮盘（按住）": ["使用物品（轻按）/打开表情轮盘（按住）"],
    "打开个性表达轮盘（按住）": ["表情轮盘按住打开"],
    "快捷指令菜单目录": ["无线电指令菜单索引"],
    "快捷指令轮盘目录": ["无线电指令轮盘索引"],
    "信号轮盘按住延迟（毫秒）": ["信号轮盘按住延迟"],
    "显示鼠标光标": ["切换鼠标光标"],
    "切换自由摄像头": ["观战者：切换自由视角"],
    "切换玩家装备可见性": ["观战者：观战玩家 1"],
    "切换小地图": ["观战者：观战玩家 2"],
    "切换瞄准线": ["观战者：观战玩家 3"],
    "跟随投射物": ["观战者：观战玩家 4"],
    "所有轮廓": ["观战者：观战玩家 5"],
    "队友轮廓": ["观战者：观战玩家 6"],
    "敌人轮廓": ["观战者：观战玩家 7"],
    "无轮廓": ["观战者：观战玩家 8"],
    "观察玩家 1": ["观战者：观战玩家 9"],
    "观察玩家 2": ["观战者：观战玩家 10"],
    "显示被观看的玩家的准星": ["显示观战准星"],
    "准星随着射击误差渐隐": ["开火错误淡出准星"],
    "使用我的主要准星覆盖所有主要准星": ["覆盖所有主准星"],
    "开镜使用基础准星": ["复制主准星（瞄准时）"],
    "准星颜色": ["颜色"],
    "轮廓厚度": ["轮廓粗细"],
    "中心点厚度": ["中心点粗细", "狙击镜中心点粗细"],
    "用准星偏移代替射击误差偏移": ["覆盖射击偏差偏移"],
    "允许垂直缩放": ["内线垂直长度", "外线垂直长度"],
    "内线厚度": ["内线粗细"],
    "外线厚度": ["外线粗细"],
    "中心点": ["狙击镜中心点"],
    "中心点颜色": ["狙击镜中心点颜色"],
    "自定义颜色": ["狙击镜中心点自定义颜色"],
    "中心点不透明度": ["狙击镜中心点不透明度"],
    "使用电池时限制FPS": ["限制帧率（使用电池时）"],
    "使用电池时FPS上限": ["使用电池时最大帧率"],
    "限制菜单FPS": ["限制帧率（菜单中）"],
    "菜单FPS上限": ["菜单中最大帧率"],
    "后台运行时限制FPS": ["限制帧率（后台）"],
    "后台运行时FPS上限": ["后台最大帧率"],
    "总是限制帧率": ["限制帧率（始终）"],
    "始终最高FPS": ["始终最大帧率"],
    "泛光质量": ["泛光"],
    "服务器刷新率": ["服务器 tick 率"],
    "CPU（游戏）时间": ["CPU 帧时间"],
    "CPU（渲染）时间": ["GPU 帧时间"],
    "网络往返抖动": ["网络往返时间抖动"],
    "音效": ["音效音量"],
    "英雄ID预览": ["视频音量"],
    "英雄选择音乐音量": ["选角音乐音量"],
    "玩家发言时调低音乐音量": ["语音通话降低音乐音量"],
    "当切出游戏窗口时将音乐静音": ["窗口失去焦点时静音音乐"],
    "环回测试": ["回环测试"],
    "房间语音聊天": ["队伍语音聊天"],  # 注意：A18 旧名“队伍语音聊天”现为 A21 的正式名，本条是 A18 的旧名
    "队伍语音聊天": ["团队语音聊天"],  # A21 旧名
    "自定义游戏期间的房间语音": ["自定义游戏中的队伍语音"],
    "房间语音激活模式": ["队伍语音激活模式"],
    "模拟环绕声（HRTF）": ["启用 HRTF", "HRTF"],
    "接收音量": ["传入语音音量"],
    "麦克风灵敏度阀值": ["麦克风灵敏度阈值"],
    "游戏": ["游戏玩法"],
    "英雄特色语音": ["特工闲聊"],
    "战术呼叫": ["战术播报"],
    "语音播报": ["播报员"],
    "VOIP减弱非战斗语音": ["语音通话降低语音播报音量"],
    "隐藏第一人称手臂（仅限观看者）": ["隐藏第一人称手臂（仅观战者）"],
    "观看者可根据队伍看到英雄的惯用手设置": ["观战者按队伍显示特工惯用手"],
    "为观看者隐藏观众视角的英雄头像": ["对观战者隐藏被观战特工头像"],
    "对观看者显示全屏致盲效果": ["对观战者全屏显示致盲效果"],
    "在超大地图上显示玩家按键绑定": ["在大地图上显示玩家按键绑定"],
    "使用非透明背景全屏超级地图": ["使用全屏不透明背景大地图"],
    "准星使用队伍颜色": ["准星颜色使用队伍颜色"],
    "队伍颜色影响观看者HUD界面": ["队伍颜色影响观战者 HUD"],
    "观看者自由镜头（快速）": ["观战自由镜头移动速度（快速）"],
    "观看者自由镜头（慢速）": ["观战自由镜头移动速度（慢速）"],
    "观看者按下可切换计分板": ["观战时按键切换计分板"],
    "隐藏轮廓与内发光轮廓": ["隐藏轮廓和菲涅尔效果"],
    "在比赛时间线显示击败与被击败的标记线": ["在比赛时间轴上显示击杀与死亡线"],
    "在比赛时间线显示终极技能使用图标": ["在比赛时间轴上以图标显示大招使用"],
    "在比赛时间线显示书签图标": ["在比赛时间轴上显示书签图标"],
    "观看阵亡玩家": ["观战已阵亡玩家"],
    "在计分板显示比赛最终统计数据": ["在计分板显示最终比赛数据"],
    "回放系统玩家出装始终可见": ["回放中始终显示玩家装备"],
    # 注意：不给“语音”（A03 正式名，太泛）、“切换变焦倍率”（K70，与狙击变焦是两行）设别名。
}
# OCR 易混字：识别名字时先做这张表的字符归一。
# 只放中文形近字。数字/字母易混（0/O、1/l/I）绝不能放这里——
# 它会把英文名里的 o/l/I 全改掉（Forward 会变成 F0rward），数字易混只在数值解析时局部处理。
OCR_CONFUSIONS = {
    "廊": "廓", "镜": "镜", "健": "键", "标": "标",
    "內": "内", "線": "线", "側": "侧", "圍": "围",
    "衞": "卫", "廣": "广", "靈": "灵", "敏": "敏",
    "経": "经", "險": "险", "髪": "发", "巻": "卷",
}

# 下拉选项表（按游戏内顺序）。None = 未查实或动态列表，识别时只读当前值、不猜选项，
# 应用时由识别点开下拉实测回填。来源：research-dropdown-options.md（2026-12-05 第二轮调研）。
# 凡标“待核实中文”的选项均为直译或单来源，须以国服客户端实拍逐字确认后才能当真值用。
OPTIONS = {
    "G01": None,  # 文本语言：约 16 种语言，动态列表，国服列表待实机
    "G02": None,  # 敌人高亮色：实拍只见当前值“黄色（默认/绿色盲配色）”，完整选项列表未展开，
    # 需一张点开下拉的截图才能收录；v4 的 4 项写法格式不对（与实拍当前值对不上），v4.1 撤回为 None
    "G07": ["旋转", "固定"],  # 双段按钮，实拍已核实
    "G08": ["保持一致", "基于面向"],  # 双段按钮，实拍已核实
    "G13": ["从不", "仅在购买阶段", "总是"],  # 显示地图区域名称：三段按钮，实拍 cn-02，当前 总是
    "G19": ["左手习惯", "右手习惯"],  # 第一人称惯用手：国服实拍 cn-02 已核实；
    # v4 误写“左手/右手”，v4.1 改正。控件形态待核实（真下拉还是双段按钮）
    "G32": ["最低", "适中", "最高"],
    # 网络缓冲：三档已核实（Minimum/Moderate/Maximum，Riot 官方开发帖）；中间档中文名“适中”待核实（猜测，不采信）
    "K09": ["步行", "奔跑"],  # 默认移动模式：双段按钮，实拍 cn-03 顺序 步行/奔跑，当前 奔跑
    "K20": ["长按使用", "开关模式"],  # 开镜瞄准：双段按钮，实拍 cn-06，当前 长按使用
    "K21": ["长按使用", "开关模式"],  # 狙击枪瞄准：有中文来源（92dong），仍待实机截图最终确认
    "K22": ["循环", "开关模式"],  # 狙击变焦：双段按钮，实拍 cn-06（K21=长按使用时本行禁用）
    "K23": ["循环", "开关模式"],  # 狙击变焦（按住）：双段按钮，实拍 cn-06（禁用态）
    "K34": ["最强", "最近装备"],  # 自动装备优先级：Strongest/Most Recently Equipped；第二档单来源，中文名待核实
    "C01": None,  # 准星配置文件：用户自建，动态列表，上限 15 个档案
    "C10": ["白色", "绿色", "黄绿色", "绿黄色", "黄色", "青色", "粉色", "红色", "自定义"],
    # 准星颜色：8 预设 + 自定义，顺序与准星代码键 c;0–8 一一对应；中文全称待实机最终确认
    "C43": ["白色", "绿色", "黄绿色", "绿黄色", "黄色", "青色", "粉色", "红色", "自定义"],
    # 狙击镜中心点颜色：同 C10，默认红色
    "C22": ["未绑定", "绑定"],  # 允许垂直缩放（内线）：双段按钮，实拍 cn-19/20
    "C33": ["未绑定", "绑定"],  # 允许垂直缩放（外线）：双段按钮，实拍 cn-19/20
    "V01": ["全屏模式", "全屏窗口模式", "窗口模式"],  # 显示模式：前两档中文已核实，“窗口模式”待核实
    "V02": None,  # 分辨率：随显示器动态，格式如 1920x1080 16:9 (144Hz)
    "V03": None,  # 显示器：随硬件动态；项名中文“显示器”还是“监视器”待核实
    "V04": ["16:9", "4:3", "21:9", "5:4", "5:3", "1:1"],  # 宽高比：动态列表，随分辨率而定
    "V05": ["宽屏", "填充"],  # 拉伸模式：双段按钮，实拍 cn-24；v4 的“信箱模式”与实拍不符，改正
    "V14": ["关闭", "开启", "开启+加速"],  # NVIDIA Reflex：Off/On/On + Boost；中文名待核实；仅 N 卡显示；用户为 A 卡，本行不显示
    "V18": ["低", "中", "高"],
    "V19": ["低", "中", "高"],
    "V20": ["低", "中", "高"],
    "V21": ["低", "中", "高"],
    "V24": ["无", "MSAA 2x", "MSAA 4x"],  # 抗锯齿：无 MSAA 8x 档
    "V25": ["1x", "2x", "4x", "8x", "16x"],  # 各向异性过滤：16x 已核实存在；Off 档存疑，不收录
    "V31": ["隐藏", "仅文字", "仅图像"],  # v4.1：三段按钮，实拍 RET2 数据页；v4 的“仅图表/两者都显示”不对
    "V32": ["隐藏", "仅文字", "仅图像"],
    "V33": ["隐藏", "仅文字", "仅图像"],
    "V34": ["隐藏", "仅文字", "仅图像"],
    "V35": ["隐藏", "仅文字", "仅图像"],
    "V36": ["隐藏", "仅文字", "仅图像"],
    "V37": ["隐藏", "仅文字", "仅图像"],
    "V38": ["隐藏", "仅文字", "仅图像"],
    "V39": ["隐藏", "仅文字", "仅图像"],
    "V40": ["隐藏", "仅文字", "仅图像"],
    "V41": ["隐藏", "仅文字", "仅图像"],
    "V42": ["隐藏", "仅文字", "仅图像"],
    "V43": ["隐藏", "仅文字", "仅图像"],
    "V44": ["隐藏", "仅文字", "仅图像"],
    "V45": ["隐藏", "仅文字", "仅图像"],
    "V46": ["隐藏", "仅文字", "仅图像"],
    "V47": None,  # 所选预设：动态列表，当前 无
    "V48": ["无", "显示文本", "显示图表"],  # 数据信息可见度等级：三段按钮，预设=无时禁用
    "V49": ["隐藏", "仅文字", "仅图像"],
    "V50": ["隐藏", "仅文字", "仅图像"],
    "V51": ["隐藏", "仅文字", "仅图像"],
    "V52": ["隐藏", "仅文字", "仅图像"],
    "V53": ["隐藏", "仅文字", "仅图像"],
    "V54": ["隐藏", "仅文字", "仅图像"],
    "V55": ["隐藏", "仅文字", "仅图像"],
    "V56": ["隐藏", "仅文字", "仅图像"],
    # V31–V46/V49–V56 数据三档：英文 Hide/Text Only/Graph Only；中文“仅图像”实拍已核实
    "A10": ["立体声", "自动检测", "单声道"],  # 扬声器配置：Stereo/Auto-Detect/Mono；“单声道”待核实
    "A12": None,  # 输出设备：随系统动态；默认“默认系统设备”（中文名待核实）
    "A13": None,  # 输入设备：随系统动态；默认“默认系统设备”（中文名待核实）
    "A20": ["按键发言", "全自动"],  # 房间语音激活模式：双段按钮，实拍 RET2 B2D6DB30，当前 按键发言
}

# 控件形态：choice 项在游戏内的实际控件形式（research-dropdown-options.md §0）。
# "dropdown" = 真下拉（▼，点开有选项列表）；"segmented" = 双段分段按钮（两选项并排，选中者底色亮，无 ▼）；
# "unknown" = 形态待核实（同页 K09 实拍为双段按钮，推测同类行亦然，但无实拍）。
# 识别/套用必须按形态分流：分段按钮直接点目标侧 + 亮度采样校验，绝不走“点开下拉”流程。
CONTROL_FORM = {
    "G01": "dropdown", "G02": "dropdown", "G07": "segmented", "G08": "segmented",
    "G13": "segmented", "G19": "segmented", "G32": "dropdown",
    "K09": "segmented", "K20": "segmented", "K21": "segmented", "K22": "segmented",
    "K23": "segmented", "K34": "segmented",
    "C01": "dropdown", "C10": "dropdown", "C43": "dropdown",
    "V01": "dropdown", "V02": "dropdown", "V03": "dropdown", "V04": "dropdown",
    "V05": "segmented", "V14": "dropdown", "V24": "dropdown", "V25": "dropdown",
    "V18": "segmented", "V19": "segmented", "V20": "segmented", "V21": "segmented",  # v4.1：高/中/低三段按钮，实拍 RET2 9A5CBC3B
    "V31": "segmented", "V32": "segmented", "V33": "segmented", "V34": "segmented",
    "V35": "segmented", "V36": "segmented", "V37": "segmented", "V38": "segmented",
    "V39": "segmented", "V40": "segmented",
    "V41": "segmented", "V42": "segmented", "V43": "segmented", "V44": "segmented",
    "V45": "segmented", "V46": "segmented",
    "V47": "dropdown", "V48": "segmented",
    "V49": "segmented", "V50": "segmented", "V51": "segmented", "V52": "segmented",
    "V53": "segmented", "V54": "segmented", "V55": "segmented", "V56": "segmented",
    "C22": "segmented", "C33": "segmented",
    "A10": "dropdown", "A12": "dropdown", "A13": "dropdown", "A20": "segmented",
}

# 滑杆量程：(最小值, 最大值, 小数位数)。用于数值校验与拖动换算。
# 小数位数决定“吻合”的容差（eps = 0.5 * 10^-小数位数）。
# 下拉选项的英文原文（与 OPTIONS 同顺序一一对应）。识别时 OCR 读到英文选项
# （如英文截图）可模糊匹配后换算回中文值；未列出的项暂无可信英文原文，不硬编。
OPTIONS_EN = {
    "G02": ["Red (Default)", "Yellow (Protanopia)", "Yellow (Deuteranopia)",
            "Purple (Tritanopia)"],
    "G07": ["Rotate", "Fixed"],
    "G08": ["Always the Same", "Based on Side"],
    "G13": ["Never", "Purchase Phase Only", "Always"],
    "G19": ["Left-Handed", "Right-Handed"],
    "G32": ["Minimum", "Moderate", "Maximum"],
    "K09": ["Walk", "Run"],
    "K20": ["Hold to Use", "Toggle"],
    "K21": ["Hold to Use", "Toggle"],
    "K22": ["Cycle", "Toggle Mode"],
    "K23": ["Cycle", "Toggle Mode"],
    "K34": ["Strongest", "Most Recently Equipped"],
    "C10": ["White", "Green", "Yellow-Green", "Green-Yellow", "Yellow",
            "Cyan", "Pink", "Red", "Custom"],  # 顺序与 OPTIONS["C10"] 对应；除 Green 外待核实
    "C43": ["White", "Green", "Yellow-Green", "Green-Yellow", "Yellow",
            "Cyan", "Pink", "Red", "Custom"],
    "V01": ["Fullscreen", "Windowed Fullscreen", "Windowed"],
    "V05": ["Widescreen", "Fill"],  # 待核实：英文原文不确定
    "V14": ["Off", "On", "On + Boost"],
    "V18": ["Low", "Medium", "High"],
    "V19": ["Low", "Medium", "High"],
    "V20": ["Low", "Medium", "High"],
    "V21": ["Low", "Medium", "High"],
    "V24": ["None", "MSAA 2x", "MSAA 4x"],
    "V25": ["1x", "2x", "4x", "8x", "16x"],
    "V31": ["Hide", "Text Only", "Graph Only"],
    "V32": ["Hide", "Text Only", "Graph Only"],
    "V33": ["Hide", "Text Only", "Graph Only"],
    "V34": ["Hide", "Text Only", "Graph Only"],
    "V35": ["Hide", "Text Only", "Graph Only"],
    "V36": ["Hide", "Text Only", "Graph Only"],
    "V37": ["Hide", "Text Only", "Graph Only"],
    "V38": ["Hide", "Text Only", "Graph Only"],
    "V39": ["Hide", "Text Only", "Graph Only"],
    "V40": ["Hide", "Text Only", "Graph Only"],
    "A10": ["Stereo", "Auto-Detect", "Mono"],
    "A20": ["Push to Talk", "Fully Automatic"],
    "C22": ["Unlinked", "Linked"],
    "C33": ["Unlinked", "Linked"],
    "V41": ["Hide", "Text Only", "Graph Only"],
    "V42": ["Hide", "Text Only", "Graph Only"],
    "V43": ["Hide", "Text Only", "Graph Only"],
    "V44": ["Hide", "Text Only", "Graph Only"],
    "V45": ["Hide", "Text Only", "Graph Only"],
    "V46": ["Hide", "Text Only", "Graph Only"],
    "V48": ["None", "Show Text", "Show Graph"],
    "V49": ["Hide", "Text Only", "Graph Only"],
    "V50": ["Hide", "Text Only", "Graph Only"],
    "V51": ["Hide", "Text Only", "Graph Only"],
    "V52": ["Hide", "Text Only", "Graph Only"],
    "V53": ["Hide", "Text Only", "Graph Only"],
    "V54": ["Hide", "Text Only", "Graph Only"],
    "V55": ["Hide", "Text Only", "Graph Only"],
    "V56": ["Hide", "Text Only", "Graph Only"],
}


SLIDER_RANGES = {
    "A05": (0, 100, 0),   # 音频滑杆漏登记：A05 是滑杆却无量程，导致几何估算被跳过
    "S10": (0, 2, 2),     # 观战自由镜头速度（快速）：量程待核实，导出值多为 0.6，暂用宽量程 0–2
    "S11": (0, 2, 2),     # 观战自由镜头速度（慢速）：量程待核实，导出值多为 0.3，暂用宽量程 0–2

    "G03": (0.01, 10.0, 2),    # 灵敏度
    "G04": (0.1, 10.0, 2),     # 狙击开镜灵敏度倍数（待核实下限）
    "G05": (0.1, 10.0, 2),     # 开镜灵敏度倍数（待核实下限）
    "G09": (0.5, 1.5, 2),      # 小地图尺寸（待核实）
    "G10": (0.5, 1.5, 2),      # 小地图缩放（待核实）
    "K48": (0, 1000, 0),       # 信号轮盘按住延迟（毫秒）（待核实上限）
    "K72": (0, 1000, 0),       # 个性表达轮盘延迟（毫秒）（待核实上限）
    "C13": (0, 1, 2), "C14": (1, 6, 0), "C16": (0, 1, 2), "C17": (1, 6, 0),
    "C20": (0, 1, 2), "C21": (0, 20, 0), "C24": (0, 10, 0),  # C22 已改为 choice，不再是滑杆
    "C25": (0, 20, 0), "C27": (0, 3, 2), "C29": (0, 3, 2),
    "C31": (0, 1, 2), "C32": (0, 10, 0), "C35": (0, 10, 0),  # C33 已改为 choice，不再是滑杆
    "C36": (0, 40, 0), "C38": (0, 3, 2), "C40": (0, 3, 2),
    "C45": (1, 4, 0), "C46": (0, 1, 2),
    "V07": (30, 1000, 0), "V09": (30, 1000, 0), "V11": (30, 1000, 0), "V13": (30, 1000, 0),  # FPS 上限是整数，实拍 60/144/30 均无小数
    "A01": (0, 100, 0), "A02": (0, 100, 0), "A03": (0, 100, 0), "A04": (0, 100, 0),
    "A30": (0, 100, 0),  # 商店视频
    "A06": (0, 100, 0), "A07": (0, 100, 0), "A14": (0, 100, 0), "A15": (0, 100, 0),
    "A17": (0, 100, 0),
}

# 键位英文 OCR 文本 -> 中文标准名（游戏为中文客户端时 OCR 一般直接出中文，
# 英文文本出现在分辨率低/字体糊导致中文识别失败的回退路径）。
KEY_EN_TO_CN = {
    "Space": "空格", "Left Shift": "左 Shift", "Right Shift": "右 Shift",
    "Left Ctrl": "左 Ctrl", "Right Ctrl": "右 Ctrl",
    "Left Alt": "左 Alt", "Right Alt": "右 Alt",
    "Tab": "Tab", "Enter": "Enter", "Caps Lock": "Caps Lock",
    "Esc": "Esc", "Backspace": "Backspace",
    "Mouse Wheel Up": "滚轮上", "Mouse Wheel Down": "滚轮下",
    # v4.2 双槽：国服客户端里滚轮显示为中文“鼠标滚轮向上/向下”（实拍 cn-03 跳跃副格），
    # 不加这两条，副格的滚轮绑定归一失败、识别会丢掉它。
    "鼠标滚轮向上": "滚轮上", "鼠标滚轮向下": "滚轮下",
    "Mouse 1": "鼠标左键", "Mouse 2": "鼠标右键", "Mouse 3": "鼠标中键",
    "Mouse 4": "鼠标侧键1", "Mouse 5": "鼠标侧键2",
    "Left Mouse Button": "鼠标左键", "Right Mouse Button": "鼠标右键",
    "Middle Mouse Button": "鼠标中键",
    "Period": "句号", "Comma": "逗号", "Semicolon": "分号",
    # v4.2：国服显示名“撇号”（'，实拍 cn-30 切换小地图），不在词表里那行认不出来。
    "Apostrophe": "撇号",
    "Left Mouse": "鼠标左键", "Right Mouse": "鼠标右键",
}

# 合法键位值词表：中文键名集合。normalize_key_value 用它判断 OCR 读到的键位值是否合法。
# 由 KEY_EN_TO_CN 的中文值 + 常见中文键名 + 单字母/数字键组成；不在词表里的值返回 None
# （标为“未识别”，绝不静默错认）。
KEY_VOCAB = set(KEY_EN_TO_CN.values()) | {
    "空格", "左 Shift", "右 Shift", "左 Ctrl", "右 Ctrl", "左 Alt", "右 Alt",
    "滚轮上", "滚轮下", "鼠标左键", "鼠标右键", "鼠标中键", "鼠标侧键1", "鼠标侧键2",
    "句号", "分号", "逗号", "上箭头", "下箭头", "左箭头", "右箭头",
    "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12",
    "Tab", "Enter", "Esc", "Backspace", "Caps Lock", "Insert", "Delete", "Home", "End",
    "Ctrl", "Shift", "Alt",
    "Page Up", "Page Down", "Print Screen", "Scroll Lock", "Pause",
    "小键盘0", "小键盘1", "小键盘2", "小键盘3", "小键盘4",
    "小键盘5", "小键盘6", "小键盘7", "小键盘8", "小键盘9",
    "小键盘+", "小键盘-", "小键盘*", "小键盘/", "小键盘.",
    "减号", "等号", "Num Lock",  # v4.3：VK 表里的减号/等号/Num Lock（KEY_SEND 早有前两个）
    "左 Shift", "右 Shift",
} | {c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"}

# 去空格小写键名查表：OCR 常把多词键名连成一个词（MouseWheelDown、LeftShift），
# normalize_key_value 用它兜底。
KEY_EN_TO_CN_NOSPACE = {k.replace(" ", "").lower(): v for k, v in KEY_EN_TO_CN.items()}
KEY_EN_TO_CN_NOSPACE.update({v.replace(" ", "").lower(): v for v in KEY_EN_TO_CN.values()})

# 中文键名 -> pyautogui 发送名（press 用）/ 鼠标按钮（click 用）。
# 值以 ("key", <pyautogui键名>) 或 ("mouse", <按钮名>) 或 ("wheel", <方向>) 表示。
KEY_SEND = {
    "空格": ("key", "space"),
    "左 Ctrl": ("key", "ctrlleft"), "右 Ctrl": ("key", "ctrlright"),
    "左 Shift": ("key", "shiftleft"), "右 Shift": ("key", "shiftright"),
    "左 Alt": ("key", "altleft"), "右 Alt": ("key", "altright"),
    "Tab": ("key", "tab"), "Enter": ("key", "enter"),
    "Caps Lock": ("key", "capslock"), "Esc": ("key", "esc"),
    "Num Lock": ("key", "numlock"),  # v4.3：VK 表里的 Num Lock
    "Backspace": ("key", "backspace"),
    "句号": ("key", "."), "逗号": ("key", ","), "分号": ("key", ";"),
    "减号": ("key", "-"), "等号": ("key", "="),
    "撇号": ("key", "'"),  # v4.2：观战-切换小地图绑的是撇号（'）
    "鼠标左键": ("mouse", "left"), "鼠标右键": ("mouse", "right"),
    "鼠标中键": ("mouse", "middle"),
    "鼠标侧键1": ("mouse", "x1"), "鼠标侧键2": ("mouse", "x2"),
    "滚轮上": ("wheel", 1), "滚轮下": ("wheel", -1),
}

# 依赖关系：某项只有在 gate 项取指定值时才可见/可改。
# 应用时先改 gate 项，再改依赖项；识别时若 gate 不满足，该项记“未出现（前置未开）”而非“未识别”。
# 格式：{item_id: [(gate_id, required_value), ...]}
DEPENDENCIES = {
    "C19": [("C05", "开")], "C20": [("C05", "开")], "C21": [("C05", "开")],
    "C22": [("C05", "开")],  # C23 已删除：链条不存在，联动就是本行自己
    "C24": [("C05", "开")], "C25": [("C05", "开")], "C26": [("C05", "开")],
    "C27": [("C05", "开")], "C28": [("C05", "开")], "C29": [("C05", "开")],
    "C30": [("C05", "开")], "C31": [("C05", "开")], "C32": [("C05", "开")],
    "C33": [("C05", "开")],  # C34 已删除：同上
    "C35": [("C05", "开")], "C36": [("C05", "开")], "C37": [("C05", "开")],
    "C38": [("C05", "开")], "C39": [("C05", "开")], "C40": [("C05", "开")],
    "C41": [("C05", "开"), ("C09", "关")],
    "C42": [("C05", "开")], "C43": [("C05", "开")], "C44": [("C05", "开"), ("C43", "自定义")],
    "C45": [("C05", "开")], "C46": [("C05", "开")],
    "C11": [("C10", "自定义")],
    "V07": [("V06", "开")], "V09": [("V08", "开")],
    "V11": [("V10", "开")], "V13": [("V12", "开")],
    "A06": [("A05", "开")], "A07": [("A05", "开")],
    # 2026-12-05 第二轮调研（research-apply-mechanics.md §3）补：
    "K22": [("K21", "开关模式")],  # 狙击枪瞄准选“长按使用”时，切换瞄准镜倍率行默认禁用（dexerto）
    "K23": [("K21", "开关模式")],  # 狙击变焦（按住）：K22 选项已改为 循环/开关模式，旧的 K22=切换 条件不成立，撤回
    "A17": [("A20", "全自动")],  # 麦克风灵敏度阀值仅在房间语音激活模式=全自动时生效
    "A20": [("A18", "开")],  # 队伍语音激活模式仅在队伍语音聊天开启时有意义
    "A19": [("A18", "开")],  # 自定义游戏中的队伍语音仅在队伍语音聊天开启时有意义
}
# 应用时优先改的 gate 项（拓扑顺序：先 gate 后依赖）。
GATE_ORDER = ["C05", "C09", "C10", "C43",  # C23/C34 已删除
              "V06", "V08", "V10", "V12", "A05", "K22"]

# ---------------- 永不应用项（v4.1 硬规则，用户 2026-12-05 定死） ----------------
# 这些项识别可以读、界面可以显示，但套用时一律跳过，绝不写进游戏。
# V01 显示模式：原因——一旦把显示模式改成“全屏”（全屏独占），工具自己就抓不到
# 游戏画面，后续识别与套用全部失效。即使识别到了当前值、即使与目标值不同，也跳过。
# 注意：用户当前如果已经是全屏独占，识别本身也可能抓不到画面（见 v4-audit.md 建议）。
NEVER_APPLY_IDS = frozenset({"V01"})
NEVER_APPLY_REASON = {
    "V01": "永不应用：改显示模式会切全屏独占，工具将抓不到游戏画面",
}
