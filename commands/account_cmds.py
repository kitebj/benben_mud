"""
汉化的账户命令
"""

from evennia.commands.default.account import (
    CmdOOCLook as DefaultCmdOOCLook,
    CmdCharCreate as DefaultCmdCharCreate,
    CmdCharDelete as DefaultCmdCharDelete,
    CmdIC as DefaultCmdIC,
    CmdOOC as DefaultCmdOOC,
    CmdSessions as DefaultCmdSessions,
    CmdWho as DefaultCmdWho,
    CmdOption as DefaultCmdOption,
    CmdPassword as DefaultCmdPassword,
    CmdQuit as DefaultCmdQuit,
    CmdColorTest as DefaultCmdColorTest,
    CmdQuell as DefaultCmdQuell,
    CmdStyle as DefaultCmdStyle,
)


class CmdOOCLook(DefaultCmdOOCLook):
    """
    在OOC状态下查看

    用法:
      look
      l
      看

    在OOC（角色外）状态下查看。
    """

    key = "look"
    aliases = ["l", "ls", "看", "查看"]
    locks = "cmd:all()"
    help_category = "通用"
    account_caller = True


class CmdCharCreate(DefaultCmdCharCreate):
    """
    创建新角色

    用法:
      charcreate <角色名> [= 描述]
      创建角色 <角色名> [= 描述]

    创建一个新角色，可选地为其提供描述。你可以在名称中使用大写字母 -
    但你始终可以使用小写字母访问你的角色。
    """

    key = "charcreate"
    aliases = ["创建角色"]
    locks = "cmd:pperm(Player)"
    help_category = "通用"
    account_caller = True


class CmdCharDelete(DefaultCmdCharDelete):
    """
    删除角色 - 此操作无法撤销！

    用法:
        chardelete <角色名>
        删除角色 <角色名>

    永久删除你的一个角色。
    """

    key = "chardelete"
    aliases = ["删除角色"]
    locks = "cmd:pperm(Player)"
    help_category = "通用"


class CmdIC(DefaultCmdIC):
    """
    进入角色（开始扮演）

    用法:
      ic <角色>
      进入 <角色>

    控制指定的角色。这将使你进入游戏世界。
    """

    key = "ic"
    aliases = ["进入角色", "扮演"]
    locks = "cmd:pperm(Player)"
    help_category = "通用"
    account_caller = True


class CmdOOC(DefaultCmdOOC):
    """
    退出角色，进入OOC状态

    用法:
      ooc
      退出角色

    退出角色（OOC）。

    这将离开你的当前角色，将你置于无形的OOC状态。
    """

    key = "ooc"
    locks = "cmd:pperm(Player)"
    aliases = ["unpuppet", "退出角色"]
    help_category = "通用"
    account_caller = True


class CmdSessions(DefaultCmdSessions):
    """
    检查你连接的会话

    用法:
      sessions
      会话

    列出当前连接到你账户的会话。
    """

    key = "sessions"
    aliases = ["会话"]
    locks = "cmd:all()"
    help_category = "通用"
    account_caller = True


class CmdWho(DefaultCmdWho):
    """
    列出当前在线的人

    用法:
      who
      doing
      在线

    显示当前在线的人。doing 是一个别名，即使对于拥有所有权限的人也限制信息显示。
    """

    key = "who"
    aliases = ["doing", "在线", "玩家"]
    locks = "cmd:all()"
    help_category = "通用"
    account_caller = True


class CmdOption(DefaultCmdOption):
    """
    设置账户选项

    用法:
      option[/save] [名称 = 值]
      选项[/保存] [名称 = 值]

    开关:
      save - 保存当前选项设置以供将来登录使用。
      clear - 清除保存的选项。

    此命令允许查看和设置客户端界面设置。注意，如果以后使用不同功能的客户端连接，保存的选项可能无法使用。
    """

    key = "option"
    aliases = ["options", "选项"]
    switch_options = ("save", "clear")
    locks = "cmd:all()"
    help_category = "通用"
    account_caller = True


class CmdPassword(DefaultCmdPassword):
    """
    更改你的密码

    用法:
      password <旧密码> = <新密码>
      密码 <旧密码> = <新密码>

    更改你的密码。请确保选择一个安全的密码。
    """

    key = "password"
    aliases = ["密码"]
    locks = "cmd:pperm(Player)"
    help_category = "通用"
    account_caller = True


class CmdQuit(DefaultCmdQuit):
    """
    退出游戏

    用法:
      quit
      退出

    开关:
      all - 断开所有连接的会话

    优雅地从游戏断开当前会话。使用 /all 开关断开所有会话。
    """

    key = "quit"
    aliases = ["退出"]
    switch_options = ("all",)
    locks = "cmd:all()"
    help_category = "通用"
    account_caller = True


class CmdColorTest(DefaultCmdColorTest):
    """
    测试你的客户端支持哪些颜色

    用法:
      color ansi | xterm256 | truecolor
      颜色 ansi | xterm256 | truecolor

    打印颜色图以及游戏中使用的颜色代码。它还测试你的客户端支持什么。选项有16色ansi（大多数mud支持）、256色xterm256标准或真彩色。不会检查你的客户端是否支持颜色 - 如果不支持，你将看到乱码。
    """

    key = "color"
    aliases = ["颜色"]
    locks = "cmd:all()"
    help_category = "通用"
    account_caller = True


class CmdQuell(DefaultCmdQuell):
    """
    使用角色的权限而不是账户的权限

    用法:
      quell
      unquell
      降级
      恢复

    通常，在扮演角色/对象时，使用账户的权限级别来确定访问权限。此命令将切换锁系统以使用被扮演对象的权限。这主要用于测试。
    分层权限降级只向下工作，因此账户不能使用更高权限的角色来提升其权限级别。
    使用 unquell 命令恢复正常操作。
    """

    key = "quell"
    aliases = ["unquell", "降级", "恢复"]
    locks = "cmd:pperm(Player)"
    help_category = "通用"
    account_caller = True


class CmdStyle(DefaultCmdStyle):
    """
    游戏内样式选项

    用法:
      style
      style <选项> = <值>
      样式
      样式 <选项> = <值>

    配置游戏内显示元素的样式，如表格边框、帮助条目等。不使用参数查看所有可用选项。
    """

    key = "style"
    aliases = ["样式"]
    switch_options = ["clear"]
    help_category = "通用"
