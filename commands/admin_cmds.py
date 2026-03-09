"""
汉化的管理命令
"""

from evennia.commands.default.admin import (
    CmdBoot as DefaultCmdBoot,
    CmdBan as DefaultCmdBan,
    CmdUnban as DefaultCmdUnban,
    CmdEmit as DefaultCmdEmit,
    CmdNewPassword as DefaultCmdNewPassword,
    CmdPerm as DefaultCmdPerm,
    CmdWall as DefaultCmdWall,
    CmdForce as DefaultCmdForce,
)


class CmdBoot(DefaultCmdBoot):
    """
    将账户踢出服务器

    用法:
      boot[/开关] <账户对象> [: 原因]
      踢出[/开关] <账户> [: 原因]

    开关:
      quiet - 静默踢出，不通知账户
      sid - 按会话ID而不是名称或dbref踢出

    将账户对象从服务器踢出。如果提供了原因，
    将显示给用户，除非设置了 /quiet。
    """

    key = "boot"
    aliases = ["踢出"]
    switch_options = ("quiet", "sid")
    locks = "cmd:perm(boot) or perm(Admin)"
    help_category = "管理"


class CmdBan(DefaultCmdBan):
    """
    封禁账户

    用法:
      ban [<名称或IP> [: 原因]]
      封禁 [<名称或IP> [: 原因]]

    不带任何参数时，显示活动封禁的编号列表。

    此命令禁止用户访问游戏。提供可选的原因，
    以便日后记住为什么实施封禁。

    通常，从服务器封禁账户比使用 accounts/delete 删除账户更可取。
    如果按名称封禁，该账户将无法再登录。

    IP（互联网协议）地址封禁允许阻止来自特定地址或子网的所有访问。
    使用星号 (*) 作为通配符。

    示例:
      ban 张三             - 封禁账户 '张三'
      ban/ip 134.233.2.111   - 封禁特定IP地址
      ban/ip 134.233.2.*     - 封禁子网中的所有地址
      ban/ip 134.233.*.*     - 更广泛的封禁

    单个IP过滤器很容易被绕过，只需更换计算机或请求新的IP地址。
    使用通配符设置广泛的IP块过滤器可能很诱人，但请记住，
    它也可能意外阻止来自同一国家或地区的无辜用户。
    """

    key = "ban"
    aliases = ["bans", "封禁"]
    locks = "cmd:perm(ban) or perm(Developer)"
    help_category = "管理"


class CmdUnban(DefaultCmdUnban):
    """
    解除账户封禁

    用法:
      unban <封禁ID>
      解封 <封禁ID>

    这将清除之前使用 ban 命令设置的账户名称/IP封禁。
    使用此命令不带参数可查看封禁的编号列表。
    使用此列表中的数字选择要解除的封禁。
    """

    key = "unban"
    aliases = ["解封"]
    locks = "cmd:perm(unban) or perm(Developer)"
    help_category = "管理"


class CmdEmit(DefaultCmdEmit):
    """
    向多个对象发送消息的管理命令

    用法:
      emit[/开关] [<对象>, <对象>, ... =] <消息>
      remit           [<对象>, <对象>, ... =] <消息>
      pemit           [<对象>, <对象>, ... =] <消息>
      发送[/开关] [<对象>, <对象>, ... =] <消息>

    开关:
      room     -  限制发送仅到房间（默认）
      accounts -  限制发送仅到账户
      contents -  同时发送到匹配对象的内容

    向选定的对象或你的周围环境发送消息。如果对象是房间，
    发送到其内容。remit 和 pemit 只是 emit 的有限形式，
    分别用于发送到房间和账户。
    """

    key = "emit"
    aliases = ["pemit", "remit", "发送"]
    switch_options = ("room", "accounts", "contents")
    locks = "cmd:perm(emit) or perm(Builder)"
    help_category = "管理"


class CmdNewPassword(DefaultCmdNewPassword):
    """
    更改账户密码

    用法:
      userpassword <用户对象> = <新密码>
      改密码 <用户> = <新密码>

    设置账户的密码。
    """

    key = "userpassword"
    aliases = ["改密码"]
    locks = "cmd:perm(newpassword) or perm(Admin)"
    help_category = "管理"


class CmdPerm(DefaultCmdPerm):
    """
    设置账户/对象的权限

    用法:
      perm[/开关] <对象> [= <权限>[,<权限>,...]]
      perm[/开关] *<账户> [= <权限>[,<权限>,...]]
      权限[/开关] <对象> [= <权限>[,<权限>,...]]

    开关:
      del     -  从<对象>或<账户>删除给定权限
      account -  在账户上设置权限（与在名称前加 * 相同）

    此命令在对象或账户上设置/清除单个权限字符串。
    如果没有给定权限，列出<对象>上的所有权限。
    """

    key = "perm"
    aliases = ["setperm", "权限"]
    switch_options = ("del", "account")
    locks = "cmd:perm(perm) or perm(Developer)"
    help_category = "管理"


class CmdWall(DefaultCmdWall):
    """
    向所有人发布公告

    用法:
      wall <消息>
      公告 <消息>

    向所有连接的会话发布公告，包括所有当前未登录的会话。
    """

    key = "wall"
    aliases = ["公告"]
    locks = "cmd:perm(wall) or perm(Admin)"
    help_category = "管理"


class CmdForce(DefaultCmdForce):
    """
    强制对象执行命令

    用法:
        force <对象>=<命令字符串>
        强制 <对象>=<命令>

    示例:
        force 张三=get 木棍
        强制 张三=拿 木棍

    强制对象执行指定的命令字符串。
    """

    key = "force"
    aliases = ["强制"]
    locks = "cmd:perm(spawn) or perm(Builder)"
    help_category = "建造"
