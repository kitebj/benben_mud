"""
汉化的通用命令
"""

from evennia.commands.default.general import (
    CmdHome as DefaultCmdHome,
    CmdLook as DefaultCmdLook,
    CmdNick as DefaultCmdNick,
    CmdInventory as DefaultCmdInventory,
    CmdGet as DefaultCmdGet,
    CmdDrop as DefaultCmdDrop,
    CmdGive as DefaultCmdGive,
    CmdSetDesc as DefaultCmdSetDesc,
    CmdSay as DefaultCmdSay,
    CmdWhisper as DefaultCmdWhisper,
    CmdPose as DefaultCmdPose,
    CmdAccess as DefaultCmdAccess,
)


class CmdHome(DefaultCmdHome):
    """
    返回你的角色家所在的位置

    用法:
      home
      回家

    将你传送到你的家所在位置。
    """

    key = "home"
    aliases = ["回家"]
    locks = "cmd:perm(home) or perm(Builder)"
    arg_regex = r"$"
    help_category = "通用"


class CmdLook(DefaultCmdLook):
    """
    查看位置或物品

    用法:
      look
      look <物品>
      look *<账户>
      看
      看 <物品>

    观察你所在的位置或周围的物品。
    """

    key = "look"
    aliases = ["l", "ls", "看", "查看"]
    locks = "cmd:all()"
    arg_regex = r"\s|$"
    help_category = "通用"


class CmdNick(DefaultCmdNick):
    """
    定义个人别名/昵称，将字符串匹配并替换为另一个

    用法:
      nick[/开关] <字符串> [= [替换字符串]]
      nick[/开关] <模板> = <替换模板>
      nick/delete <字符串> 或 编号
      nicks
      别名

    开关:
      inputline - 在输入行上替换（默认）
      object    - 在物品查找时替换
      account   - 在账户查找时替换
      list      - 显示所有定义的别名（也可用 "nicks" 或 "别名"）
      delete    - 按列表中的编号删除别名
      clearall  - 清除所有别名

    示例:
      nick hi = say 大家好，我是张三！
      nick/object 汤姆 = 那个高个子男人
      nick 建造 $1 $2 = create/drop $1;$2
      nick 告诉 $1 $2=page $1=$2
      nick tm?$1=page tallman=$1
      nick tm\\=$1=page tallman=$1

    'nick' 是个人字符串替换。使用 $1, $2, ... 来捕获参数。
    将最后一个 $-标记不加结尾空格以捕获所有剩余文本。你也可以
    在左侧 <字符串> 中使用 unix-glob 匹配：

        * - 匹配所有内容
        ? - 匹配 0 或 1 个单个字符
        [abcd] - 以任意顺序匹配这些字符
        [!abcd] - 匹配不在这些字符中的所有内容
        \\= - 转义你想在 <字符串> 中使用的字面 '='

    注意，此命令实际上不会重命名或更改任何物品 - 你的别名
    只对你自己可用。如果你想为所有人永久添加关键词到物品，
    你需要建造权限和 alias 命令。
    """

    key = "nick"
    switch_options = ("inputline", "object", "account", "list", "delete", "clearall")
    aliases = ["nickname", "nicks", "别名", "昵称"]
    locks = "cmd:all()"
    help_category = "通用"


class CmdInventory(DefaultCmdInventory):
    """
    查看背包

    用法:
      inventory
      inv
      i
      背包
      物品

    显示你携带的物品。
    """

    key = "inventory"
    aliases = ["inv", "i", "背包", "物品"]
    locks = "cmd:all()"
    arg_regex = r"$"
    help_category = "通用"


class CmdGet(DefaultCmdGet):
    """
    捡起物品

    用法:
      get <物品>
      拿 <物品>
      捡起 <物品>

    从你所在位置捡起一个物品并放入你的背包。
    """

    key = "get"
    aliases = ["grab", "拿", "捡起", "拾取"]
    locks = "cmd:all()"
    arg_regex = r"\s|$"
    help_category = "通用"


class CmdDrop(DefaultCmdDrop):
    """
    放下物品

    用法:
      drop <物品>
      丢 <物品>
      放下 <物品>

    让你将背包中的物品放到你当前所在的位置。
    """

    key = "drop"
    aliases = ["丢", "放下"]
    locks = "cmd:all()"
    arg_regex = r"\s|$"
    help_category = "通用"


class CmdGive(DefaultCmdGive):
    """
    将物品给予他人

    用法:
      give <背包中的物品> <to||=> <目标>
      给 <物品> = <目标>

    将背包中的物品给予另一个人，放入他们的背包。
    """

    key = "give"
    aliases = ["给"]
    rhs_split = ("=", " to ", " 给 ")
    locks = "cmd:all()"
    arg_regex = r"\s|$"
    help_category = "通用"


class CmdSetDesc(DefaultCmdSetDesc):
    """
    描述你自己

    用法:
      setdesc <描述>
      描述 <描述>

    为自己添加描述。当别人查看你时，
    将能看到这段描述。
    """

    key = "setdesc"
    aliases = ["描述"]
    locks = "cmd:all()"
    arg_regex = r"\s|$"
    help_category = "通用"


class CmdSay(DefaultCmdSay):
    """
    以你的角色身份说话

    用法:
      say <消息>
      说 <消息>
      " <消息>

    与你当前位置的人交谈。
    """

    key = "say"
    aliases = ['"', "'", "说"]
    locks = "cmd:all()"
    arg_regex = None
    help_category = "通用"


class CmdWhisper(DefaultCmdWhisper):
    """
    以你的角色身份私下对另一人说话

    用法:
      whisper <角色> = <消息>
      whisper <角色1>, <角色2> = <消息>
      耳语 <角色> = <消息>
      私聊 <角色> = <消息>

    与你当前位置的一个或多个角色私下交谈，房间中的其他人不会知道。
    """

    key = "whisper"
    aliases = ["耳语", "私聊"]
    locks = "cmd:all()"
    help_category = "通用"


class CmdPose(DefaultCmdPose):
    """
    做出一个动作

    用法:
      pose <动作文本>
      pose's <动作文本>
      : <动作文本>

    示例:
      pose 站在墙边，微笑着。
       -> 其他人将看到:
      汤姆站在墙边，微笑着。

    描述正在进行的动作。动作文本将自动以你的名字开头。
    """

    key = "pose"
    aliases = [":", "emote", "动作", "表情"]
    locks = "cmd:all()"
    arg_regex = None
    help_category = "通用"


class CmdAccess(DefaultCmdAccess):
    """
    显示你当前的游戏权限

    用法:
      access
      权限

    此命令显示权限层次结构以及你所属的权限组。
    """

    key = "access"
    aliases = ["groups", "hierarchy", "权限"]
    locks = "cmd:all()"
    arg_regex = r"$"
    help_category = "通用"
