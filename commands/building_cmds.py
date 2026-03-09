"""
汉化的建造命令
"""

from evennia.commands.default.building import (
    CmdSetObjAlias as DefaultCmdSetObjAlias,
    CmdCopy as DefaultCmdCopy,
    CmdCpAttr as DefaultCmdCpAttr,
    CmdMvAttr as DefaultCmdMvAttr,
    CmdCreate as DefaultCmdCreate,
    CmdDesc as DefaultCmdDesc,
    CmdDestroy as DefaultCmdDestroy,
    CmdDig as DefaultCmdDig,
    CmdTunnel as DefaultCmdTunnel,
    CmdLink as DefaultCmdLink,
    CmdUnLink as DefaultCmdUnLink,
    CmdSetHome as DefaultCmdSetHome,
    CmdListCmdSets as DefaultCmdListCmdSets,
    CmdName as DefaultCmdName,
    CmdOpen as DefaultCmdOpen,
    CmdSetAttribute as DefaultCmdSetAttribute,
    CmdTypeclass as DefaultCmdTypeclass,
    CmdWipe as DefaultCmdWipe,
    CmdLock as DefaultCmdLock,
    CmdExamine as DefaultCmdExamine,
    CmdFind as DefaultCmdFind,
    CmdTeleport as DefaultCmdTeleport,
    CmdTag as DefaultCmdTag,
    CmdSpawn as DefaultCmdSpawn,
)
from evennia.commands.default.help import CmdSetHelp as DefaultCmdSetHelp


class CmdSetObjAlias(DefaultCmdSetObjAlias):
    """
    设置对象的别名

    用法:
      alias <对象> = <别名>[,<别名>,...]
      alias/remove <对象> = <别名>
      alias/remove <对象> = <别名>[,<别名>,...]
      alias/remove <对象> = all
      alias <对象> =
      alias <对象>

    开关:
      remove - 移除别名而不是添加

    示例:
      alias 长剑 = 剑,武器,宝剑
      alias/remove 长剑 = 宝剑
      alias/remove 长剑 = all

    为对象设置别名。对象可以用多个名称引用。
    搜索时，对象的优先级是：主键 > 别名。
    """

    key = "alias"
    aliases = ["@alias"]
    switch_options = ("remove",)
    locks = "cmd:perm(alias) or perm(Builder)"
    help_category = "建造"


class CmdCopy(DefaultCmdCopy):
    """
    复制一个对象

    用法:
      copy[/switch] <原对象> [= <新名称>[:<新类型路径>]]

    开关:
      reset - 复制但不保留原对象的属性

    示例:
      copy 长剑
      copy 长剑 = 短剑
      copy/reset 长剑 = 短剑

    创建对象的精确副本。新对象将具有与原对象相同的
    属性、描述和类型，除非使用 /reset 开关。
    """

    key = "copy"
    aliases = ["@copy"]
    switch_options = ("reset",)
    locks = "cmd:perm(copy) or perm(Builder)"
    help_category = "建造"


class CmdCpAttr(DefaultCmdCpAttr):
    """
    复制对象的属性到另一个对象

    用法:
      cpattr[/switch] <对象1>/<属性> = <对象2>/<属性>
      cpattr[/switch] <对象1>/<属性> = <对象2>

    开关:
      move - 移动属性而不是复制（原对象将失去该属性）

    示例:
      cpattr 玩家1/等级 = 玩家2/等级
      cpattr/move 宝箱/金币 = 玩家

    将一个对象的属性复制到另一个对象。如果目标属性已存在，
    它将被覆盖。
    """

    key = "cpattr"
    aliases = ["@cpattr"]
    switch_options = ("move",)
    locks = "cmd:perm(cpattr) or perm(Builder)"
    help_category = "建造"


class CmdMvAttr(DefaultCmdMvAttr):
    """
    移动对象的属性到另一个对象

    用法:
      mvattr <对象1>/<属性> = <对象2>/<属性>
      mvattr <对象1>/<属性> = <对象2>

    示例:
      mvattr 玩家1/等级 = 玩家2/等级
      mvattr 宝箱/金币 = 玩家

    将一个对象的属性移动到另一个对象。原对象将失去该属性。
    如果目标属性已存在，它将被覆盖。
    """

    key = "mvattr"
    aliases = ["@mvattr"]
    locks = "cmd:perm(mvattr) or perm(Builder)"
    help_category = "建造"


class CmdCreate(DefaultCmdCreate):
    """
    创建新对象

    用法:
      create <对象名>[;别名;...][:类型路径]
      create <对象名> = <位置>

    示例:
      create 长剑
      create 长剑;宝剑;神剑
      create 宝箱:types.objects.Container
      create 魔法书 = 张三

    创建一个新对象。如果不指定类型，将使用默认对象类型。
    可以设置别名，用分号分隔。
    """

    key = "create"
    aliases = ["@create", "新建", "创建"]
    locks = "cmd:perm(create) or perm(Builder)"
    help_category = "建造"


class CmdDesc(DefaultCmdDesc):
    """
    设置对象的描述

    用法:
      desc <描述文本>
      desc <对象> = <描述文本>
      desc <对象> =

    示例:
      desc 这是一把锋利的长剑。
      desc 长剑 = 这是一把锋利的长剑。
      desc 长剑 =

    设置对象的描述。如果不指定对象，将设置当前房间的描述。
    使用 = 而不带文本将清除描述。
    """

    key = "desc"
    aliases = ["@desc", "描述"]
    locks = "cmd:perm(desc) or perm(Builder)"
    help_category = "建造"


class CmdDestroy(DefaultCmdDestroy):
    """
    销毁对象

    用法:
      destroy[/switch] <对象>

    开关:
      force - 强制销毁，即使对象有内容

    示例:
      destroy 长剑
      destroy/force 房间

    永久删除一个对象。请谨慎使用！
    如果对象包含其他对象，需要使用 /force 开关。
    """

    key = "destroy"
    aliases = ["@destroy", "del", "delete", "销毁", "删除"]
    switch_options = ("force",)
    locks = "cmd:perm(destroy) or perm(Builder)"
    help_category = "建造"


class CmdDig(DefaultCmdDig):
    """
    挖掘新房间

    用法:
      dig[/switch] <房间名> = <出口名>[,<别名>;...],<返回出口名>
      dig[/switch] <房间名> = <出口名>[,<别名>;...]
      dig[/switch] <房间名>

    开关:
      tel - 挖掘后传送到新房间

    示例:
      dig 森林 = 森林入口;north;n,返回;back;south;s
      dig 森林 = 森林入口
      dig/tel 森林

    创建一个新房间并可选地创建连接到它的出口。
    房间名可以包含别名，用分号分隔。
    """

    key = "dig"
    aliases = ["@dig", "挖掘"]
    switch_options = ("tel",)
    locks = "cmd:perm(dig) or perm(Builder)"
    help_category = "建造"


class CmdTunnel(DefaultCmdTunnel):
    """
    挖掘出口到指定方向

    用法:
      tunnel[/switch] <方向>

    开关:
      oneway - 只创建单向出口
      tel - 挖掘后传送到新房间

    示例:
      tunnel north
      tunnel/oneway east
      tunnel/tel west

    在当前房间指定方向挖掘一个出口，并在相邻位置创建一个新房间。
    默认会创建双向出口。
    """

    key = "tunnel"
    aliases = ["@tunnel", "隧道"]
    switch_options = ("oneway", "tel")
    locks = "cmd:perm(tunnel) or perm(Builder)"
    help_category = "建造"


class CmdLink(DefaultCmdLink):
    """
    设置出口的目标

    用法:
      link <出口> = <目标>
      link <出口> =

    示例:
      link 北门 = #2
      link 北门 = 森林
      link 北门 =

    将出口连接到目标房间。使用 = 而不带目标将断开连接。
    """

    key = "link"
    aliases = ["@link", "连接"]
    locks = "cmd:perm(link) or perm(Builder)"
    help_category = "建造"


class CmdUnLink(DefaultCmdUnLink):
    """
    断开出口的目标

    用法:
      unlink <出口>

    示例:
      unlink 北门

    断开出口与其目标房间的连接。
    """

    key = "unlink"
    aliases = ["@unlink", "断开"]
    locks = "cmd:perm(unlink) or perm(Builder)"
    help_category = "建造"


class CmdSetHome(DefaultCmdSetHome):
    """
    设置对象的家

    用法:
      sethome <对象> = <位置>
      sethome <对象> =

    示例:
      sethome 张三 = #2
      sethome 张三 = 广场
      sethome 张三 =

    设置对象的"家"位置。当对象使用 'home' 命令时，
    将被传送到这个位置。使用 = 而不带位置将清除家的设置。
    """

    key = "sethome"
    aliases = ["@sethome", "设置家"]
    locks = "cmd:perm(sethome) or perm(Builder)"
    help_category = "建造"


class CmdName(DefaultCmdName):
    """
    重命名对象

    用法:
      name <对象> = <新名称>

    示例:
      name 长剑 = 锋利的宝剑
      name me = 勇者

    更改对象的名称。可以使用 'me' 或 'self' 指代自己。
    """

    key = "name"
    aliases = ["@name", "rename", "命名", "重命名"]
    locks = "cmd:perm(name) or perm(Builder)"
    help_category = "建造"


class CmdOpen(DefaultCmdOpen):
    """
    创建新出口

    用法:
      open <出口名>[,<别名>;...] = <目标房间>

    示例:
      open 北门,north;n = #2
      open 北门 = 森林

    在当前房间创建一个出口，连接到目标房间。
    可以设置别名，用分号分隔。
    """

    key = "open"
    aliases = ["@open", "开门"]
    locks = "cmd:perm(open) or perm(Builder)"
    help_category = "建造"


class CmdSetAttribute(DefaultCmdSetAttribute):
    """
    设置对象的属性

    用法:
      set <对象>/<属性> = <值>
      set <对象>/<属性> =
      set <对象>/<属性>

    示例:
      set 长剑/伤害 = 10
      set 长剑/描述 = 一把锋利的长剑
      set 长剑/伤害
      set 长剑/伤害 =

    设置对象的属性。使用 = 而不带值将删除属性。
    只使用 <对象>/<属性> 将显示当前值。
    """

    key = "set"
    aliases = ["@set", "设置"]
    locks = "cmd:perm(set) or perm(Builder)"
    help_category = "建造"


class CmdTypeclass(DefaultCmdTypeclass):
    """
    更改对象的类型类

    用法:
      typeclass[/switch] <对象> = <类型路径>
      typeclass[/switch] <对象>

    开关:
      force - 强制更改，即使对象有内容
      reset - 重置对象的所有属性

    示例:
      typeclass 长剑 = types.objects.Weapon
      typeclass/force 房间 = types.rooms.DarkRoom

    更改对象的类型类。这将改变对象的行为方式。
    请谨慎使用！
    """

    key = "typeclass"
    aliases = ["@typeclass", "tc", "类型"]
    switch_options = ("force", "reset")
    locks = "cmd:perm(typeclass) or perm(Builder)"
    help_category = "建造"


class CmdWipe(DefaultCmdWipe):
    """
    清除对象的所有属性

    用法:
      wipe <对象>

    示例:
      wipe 长剑

    清除对象的所有属性。这将删除所有自定义数据，
    但保留对象本身。请谨慎使用！
    """

    key = "wipe"
    aliases = ["@wipe", "清除"]
    locks = "cmd:perm(wipe) or perm(Builder)"
    help_category = "建造"


class CmdLock(DefaultCmdLock):
    """
    设置对象的锁

    用法:
      lock <对象> = <锁字符串>
      lock <对象>
      lock <对象> =

    示例:
      lock 长剑 = get:all();use:all()
      lock 长剑
      lock 长剑 =

    设置对象的锁字符串。锁控制谁可以对对象执行操作。
    使用 = 而不带值将清除所有锁。
    只使用 <对象> 将显示当前锁设置。
    """

    key = "lock"
    aliases = ["@lock", "锁"]
    locks = "cmd:perm(lock) or perm(Builder)"
    help_category = "建造"


class CmdExamine(DefaultCmdExamine):
    """
    详细检查对象

    用法:
      examine[/switch] [<对象>]

    开关:
      brief - 简要模式，只显示基本信息

    示例:
      examine
      examine 长剑
      examine/brief 长剑

    显示对象的详细信息，包括属性、锁、别名等。
    如果不指定对象，将检查当前房间。
    """

    key = "examine"
    aliases = ["@examine", "ex", "检查", "查看"]
    switch_options = ("brief",)
    locks = "cmd:perm(examine) or perm(Builder)"
    help_category = "建造"


class CmdFind(DefaultCmdFind):
    """
    搜索对象

    用法:
      find[/switch] <名称或#dbref>

    开关:
      room - 只搜索房间
      exit - 只搜索出口
      char - 只搜索角色

    示例:
      find 长剑
      find #123
      find/room 森林

    在游戏中搜索对象。可以使用名称或 #dbref。
    可以使用开关限制搜索类型。
    """

    key = "find"
    aliases = ["@find", "搜索"]
    switch_options = ("room", "exit", "char")
    locks = "cmd:perm(find) or perm(Builder)"
    help_category = "建造"


class CmdTeleport(DefaultCmdTeleport):
    """
    传送对象

    用法:
      teleport[/switch] [<对象> = ] <目标>
      teleport[/switch] [<对象> = ] home

    开关:
      quiet - 静默传送，不显示消息
      intoexit - 传送到出口内部
      tonone - 传送到空位置（None）
      loc - 传送到目标的位置而不是目标内部

    示例:
      teleport 张三 = #2
      teleport 张三 = 森林
      teleport 张三 = home
      teleport/quiet 张三 = 森林

    将对象传送到目标位置。如果不指定对象，将传送你自己。
    管理员和更高权限的用户总是可以传送。
    """

    key = "teleport"
    aliases = ["@teleport", "tel", "传送", "瞬移"]
    switch_options = ("quiet", "intoexit", "tonone", "loc")
    locks = "cmd:perm(teleport) or perm(Builder)"
    help_category = "建造"


class CmdTag(DefaultCmdTag):
    """
    管理对象的标签

    用法:
      tag[/del] <对象> [= <标签>[:<分类>]]
      tag/search <标签>[:<分类>]

    开关:
      search - 返回所有具有给定标签的对象
      del - 移除给定标签。如果没有指定标签，清除对象上的所有标签

    示例:
      tag 长剑 = 武器
      tag 长剑 = 武器:装备
      tag/search 武器
      tag/del 长剑 = 武器

    操作和列出对象上的标签。标签允许快速分组和搜索对象。
    如果只给出 <对象>，列出对象上的所有标签。
    分类可用于对标签本身进行分组。
    """

    key = "tag"
    aliases = ["@tag", "tags", "标签"]
    switch_options = ("search", "del")
    locks = "cmd:perm(tag) or perm(Builder)"
    help_category = "建造"


class CmdListCmdSets(DefaultCmdListCmdSets):
    """
    列出对象的命令集

    用法:
      cmdsets <对象>
      cmdsets

    示例:
      cmdsets
      cmdsets 这里
      cmdsets 张三

    列出当前对象的命令集。如果不指定对象，将列出当前房间的命令集。
    """

    key = "cmdsets"
    aliases = ["@cmdsets", "命令集"]
    locks = "cmd:perm(listcmdsets) or perm(Builder)"
    help_category = "建造"


class CmdSetHelp(DefaultCmdSetHelp):
    """
    编辑帮助数据库

    用法:
      sethelp[/开关] <主题>[[;别名;别名][,分类[,锁]]
                [= <文本或新值>]

    开关:
      edit - 打开行编辑器编辑主题的帮助文本
      replace - 覆盖现有帮助主题
      append - 在现有主题末尾添加文本，中间加换行
      extend - 类似 append，但不加换行
      category - 更改现有帮助主题的分类
      locks - 更改现有帮助主题的锁
      delete - 删除帮助主题

    示例:
      sethelp 传说 = 在很久以前...
      sethelp/append 偷窃,盗贼 = 这可以偷取...
      sethelp/replace 偷窃, ,attr(is_thief) = 这可以偷取...
      sethelp/edit 盗贼
      sethelp/locks 盗贼 = read:all()
      sethelp/category 盗贼 = 职业

    如果没有指定分类，将使用 settings.DEFAULT_HELP_CATEGORY 分类。
    如果没有指定锁字符串，所有人都可以阅读帮助条目。
    子主题嵌入在帮助文本中。

    # 子主题

    ## 添加子主题

    子主题有助于将长帮助条目分解为子部分。用户可以使用
    |whelp 主题/子主题/...|n 访问子主题。子主题与主主题一起创建和存储。

    要添加子主题，请在帮助文本末尾的新行上添加文本 '# SUBTOPICS'。
    之后你可以添加任意数量的子主题，每个子主题以
    '## <子主题名>' 开头，后跟该子主题的帮助文本。
    使用 '### <子子主题名>' 添加子-子主题，依此类推。最大深度为 5。
    子主题的标题不区分大小写，可以由多个单词组成 -
    用户可以通过输入部分匹配来访问它。

    例如：

    | <主题> 的主帮助文本
    |
    | # SUBTOPICS
    |
    | ## 关于
    |
    | '<主题>/关于' 子主题的文本
    |
    | ### 更多关于信息
    |
    | '<主题>/关于/更多关于信息' 子-子主题的文本
    |
    | ## 额外
    |
    | '<主题>/额外' 子主题的文本

    """

    key = "sethelp"
    aliases = ["@sethelp", "设置帮助"]
    switch_options = ("edit", "replace", "append", "extend", "category", "locks", "delete")
    locks = "cmd:perm(Helper)"
    help_category = "建造"


class CmdSpawn(DefaultCmdSpawn):
    """
    从原型生成对象

    用法:
      spawn[/noloc] <原型键>
      spawn[/noloc] <原型字典>

      spawn/search [原型键][;标签[,标签]]
      spawn/list [标签, 标签, ...]
      spawn/list modules    - 只列出基于模块的原型
      spawn/show [<原型键>]
      spawn/update <原型键>

      spawn/save <原型字典>
      spawn/edit [<原型键>]
      olc     - 等同于 spawn/edit

    开关:
      noloc - 允许位置为 None 如果没有明确指定。否则，
              位置将默认为调用者当前位置。
      search - 按名称或标签搜索原型。
      list - 列出可用原型，可选按标签限制。
      show, examine - 按键检查原型。如果没有给出，行为类似于 list。
      raw - 将原型的原始字典显示为一行字符串以供手动编辑。
      save - 将原型保存到数据库。它将被 /list 列出。
      delete - 从数据库删除原型，如果允许的话。
      update - 查找具有相同 prototype_key 的现有对象并更新
               它们为给定原型的最新版本。如果与 /save 一起给出，
               将自动更新所有具有旧版本原型的对象而不先询问。
      edit, menu, olc - 在菜单界面中创建/操作原型。

    示例:
      spawn GOBLIN
      spawn {"key":"goblin", "typeclass":"monster.Monster", "location":"#2"}
      spawn/save {"key": "grunt", prototype: "goblin"};;mobs;edit:all()

    字典键:
      |wprototype_parent  |n - 要使用的父原型名称。如果未设置 typeclass，则为必需。
                        可以是路径或列表，用于多重继承（从左到右继承）。
                        如果设置，其中一个父原型必须有 typeclass。
      |wtypeclass  |n - 字符串。如果未设置 prototype_parent，则为必需。
      |wkey        |n - 字符串，主要对象标识符
      |wlocation   |n - 这应该是有效的对象或 #dbref
      |whome       |n - 有效对象或 #dbref
      |wdestination|n - 仅对出口有效（对象或 dbref）
      |wpermissions|n - 字符串或权限字符串列表
      |wlocks      |n - 锁字符串
      |waliases    |n - 字符串或字符串列表
      |wndb_|n<name>  - ndb 属性的值（ndb_ 被剥离）

      |wprototype_key|n   - 此原型的名称。唯一。用于从数据库存储/检索
                            以及更新现有原型对象（如果需要）。
      |wprototype_desc|n  - 此原型的描述。用于列表中
      |wprototype_locks|n - 此原型的锁。限制谁可以使用原型
      |wprototype_tags|n  - 此原型的标签。用于查找原型

      任何其他关键字都被解释为属性及其值。

    可用原型在 settings.PROTOTYPE_MODULES 中设置的模块中全局定义。
    如果 spawn 不带参数使用，它将显示可用原型的列表。

    """

    key = "spawn"
    aliases = ["@spawn", "@olc", "生成"]
    switch_options = (
        "noloc",
        "search",
        "list",
        "show",
        "raw",
        "examine",
        "save",
        "delete",
        "menu",
        "olc",
        "update",
        "edit",
    )
    locks = "cmd:perm(spawn) or perm(Builder)"
    help_category = "建造"
