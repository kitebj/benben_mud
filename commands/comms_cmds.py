"""
汉化的通讯命令
"""

from evennia.commands.default.comms import (
    CmdChannel as DefaultCmdChannel,
    CmdPage as DefaultCmdPage,
    CmdIRC2Chan as DefaultCmdIRC2Chan,
    CmdIRCStatus as DefaultCmdIRCStatus,
    CmdRSS2Chan as DefaultCmdRSS2Chan,
    CmdGrapevine2Chan as DefaultCmdGrapevine2Chan,
    CmdDiscord2Chan as DefaultCmdDiscord2Chan,
)


class CmdChannel(DefaultCmdChannel):
    """
    使用和游戏中的频道。

    用法:
      channel 频道名 <消息>
      channel 频道名 = <消息>
      channel        (显示所有订阅)
      channel/all    (显示可用频道)
      channel/alias 频道名 = 别名[;别名...]
      channel/unalias 别名
      channel/who 频道名
      channel/history 频道名 [= 索引]
      channel/sub 频道名 [= 别名[;别名...]]
      channel/unsub 频道名[,频道名, ...]
      channel/mute 频道名[,频道名,...]
      channel/unmute 频道名[,频道名,...]

      channel/create 频道名[;别名;别名[:类型类]] [= 描述]
      channel/destroy 频道名 [= 原因]
      channel/desc 频道名 = 描述
      channel/lock 频道名 = 锁字符串
      channel/unlock 频道名 = 锁字符串
      channel/ban 频道名   (列出封禁)
      channel/ban[/quiet] 频道名[, 频道名, ...] = 订阅者名 [: 原因]
      channel/unban[/quiet] 频道名[, 频道名, ...] = 订阅者名
      channel/boot[/quiet] 频道名[,频道名,...] = 订阅者名 [: 原因]

    # 子主题

    ## 发送

    用法: channel 频道名 消息
           channel 频道名 = 消息  (频道名中有空格)

    这将向频道发送消息。注意，你很少会这样使用此命令；
    相反，你可以使用别名

        频道名 <消息>
        频道别名 <消息>

    例如

        public 你好世界
        pub 你好世界

    （此快捷方式对包含空格的别名不起作用）

    有关设置频道别名的帮助，请参阅 channel/alias。

    ## alias 和 unalias

    用法: channel/alias 频道 = 别名[;别名[;别名...]]
           channel/unalias 别名
           channel    - 这将列出你的订阅和每个频道的别名

    为引用频道设置一个或多个个人别名。例如：

        channel/alias 战士公会 = 战士;wguild;warchannel;warrior guild

    现在你可以使用所有这些向频道发送：

        战士公会 你好
        战士 你好
        wguild 你好
        warchannel 你好

    注意，如果别名中有空格，这将不起作用。所以
    'warrior guild' 别名必须使用 `channel` 命令：

        channel warrior guild = 你好

    可以使用 '/unalias' 开关一次删除一个频道别名。

    ## who

    用法: channel/who 频道名

    列出频道的订阅者。显示谁当前离线或正在静音频道。
    正在"静音"的订阅者将看不到发送到频道的消息（使用 channel/mute 静音频道）。

    ## history

    用法: channel/history 频道 [= 索引]

    这将显示频道历史的最后 |c20|n 行。通过提供索引号，
    你将回退那么多行，然后查看那 20 行。

    例如：

        channel/history public = 35

    将回退 35 行，并从该点显示前 20 行（即
    第 -35 到 -55 行）。

    ## sub 和 unsub

    用法: channel/sub 频道 [=别名[;别名;...]]
           channel/unsub 频道

    这将订阅你到一个频道，并可选择为你分配个人快捷方式
    以向该频道发送（请参阅别名）。取消订阅时，
    你的所有个人别名也将被删除。

    ## mute 和 unmute

    用法: channel/mute 频道名
           channel/unmute 频道名

    静音会静音来自频道的所有输出，而实际上不会取消订阅。
    其他频道成员将在 /who 列表中看到你已经静音。
    向频道发送消息将自动取消静音。

    ## create 和 destroy

    用法: channel/create 频道名[;别名;别名[:类型类]] [= 描述]
           channel/destroy 频道名 [= 原因]

    创建新频道（或销毁你控制的频道）。你将自动
    加入你创建的频道，所有人将被踢出并失去对销毁频道的所有别名。

    ## lock 和 unlock

    用法: channel/lock 频道名 = 锁字符串
           channel/unlock 频道名 = 锁字符串

    注意: 这是管理员命令。

    锁字符串的形式为 locktype:lockfunc()。频道理解三种
    锁类型：
        listen - 谁可以收听或加入频道。
        send - 谁可以向频道发送消息
        control - 谁控制频道。这通常是创建频道的人。

    常见的锁函数是 all() 和 perm()。要使频道所有人都可以收听但只有建造者可以发言，使用：

        listen:all()
        send: perm(Builders)

    ## boot 和 ban

    用法:
           channel/boot[/quiet] 频道名[,频道名,...] = 订阅者名 [: 原因]
           channel/ban 频道名[, 频道名, ...] = 订阅者名 [: 原因]
           channel/unban 频道名[, 频道名, ...] = 订阅者名
           channel/unban 频道名
           channel/ban 频道名    (列出封禁)

    踢出将暂时将指定订阅者踢出频道。
    """

    key = "channel"
    aliases = ["@channel", "频道", "chan"]
    help_category = "通讯"


class CmdPage(DefaultCmdPage):
    """
    向其他账户发送私信

    用法:
      page <账户> = <消息>
      page <账户1>, <账户2> = <消息>
      page/last
      page/list
      page <编号>
      私信 <账户> = <消息>
      私聊 <账户> = <消息>

    开关:
      last - 查看你最后发送的私信
      list - 查看最近的私信历史

    示例:
      page 张三 = 你好！
      page 张三, 李四 = 大家好！
      page/last
      page/list
      page 5

    向其他账户发送私信。如果接收者离线，
    他们将在下次登录时收到消息。
    """

    key = "page"
    aliases = ["@page", "私信", "私聊", "p", "tell", "whisper"]
    switch_options = ("last", "list")
    locks = "cmd:not pperm(page_banned)"
    help_category = "通讯"
    account_caller = True


class CmdIRC2Chan(DefaultCmdIRC2Chan):
    """
    将 Evennia 频道链接到外部 IRC 频道

    用法:
      irc2chan[/开关] <evennia频道> = <irc网络> <端口> <#irc频道> <机器人名>[:类型类]
      irc2chan/delete 机器人名|#dbid

    开关:
      /delete     - 这将删除机器人并删除与频道的 irc 连接。
                    需要机器人名或 #dbid 作为输入。
      /remove     - /delete 的别名
      /disconnect - /delete 的别名
      /list       - 显示所有 irc<->evennia 映射
      /ssl        - 使用 SSL 加密连接

    示例:
      irc2chan myircchan = irc.dalnet.net 6667 #mychannel evennia-bot
      irc2chan public = irc.freenode.net 6667 #evgaming #evbot:accounts.mybot.MyBot

    这将创建一个 IRC 机器人，连接到给定的 IRC 网络和频道。
    如果给定自定义类型类路径，将使用它而不是默认的机器人类。
    机器人将在 evennia 频道和 IRC 频道之间中继所有消息。
    机器人将在服务器启动时自动连接，因此此命令只需执行一次。
    /disconnect 开关将永久删除机器人。要仅暂时停用它，请改用 |wservices|n 命令。
    提供可选的机器人类路径以使用自定义机器人。
    """

    key = "irc2chan"
    aliases = ["@irc2chan"]
    switch_options = ("delete", "remove", "disconnect", "list", "ssl")
    locks = "cmd:serversetting(IRC_ENABLED) and pperm(Developer)"
    help_category = "通讯"


class CmdIRCStatus(DefaultCmdIRCStatus):
    """
    检查和重启 IRC 机器人。

    用法:
        ircstatus [#dbref ping | nicklist | reconnect]

    如果没有给出参数，将返回所有机器人的列表（如 irc2chan/list）。
    'ping' 参数将通过服务器 ping IRC 网络以查看连接是否仍然响应。
    'nicklist' 参数（别名是 'who' 和 'users'）将返回远程 IRC 频道上的用户列表。
    最后，'reconnect' 将强制客户端断开连接并重新连接。
    如果客户端静默失去连接，这可能是最后的手段（如果远程网络遇到网络问题，可能会发生这种情况）。
    在重新连接期间，发送到任一频道的消息将丢失。
    """

    key = "ircstatus"
    locks = "cmd:serversetting(IRC_ENABLED) and perm(ircstatus) or perm(Builder))"
    help_category = "通讯"


class CmdRSS2Chan(DefaultCmdRSS2Chan):
    """
    将 Evennia 频道链接到外部 RSS 源

    用法:
      rss2chan[/开关] <evennia频道> = <rss_url>

    开关:
      /disconnect - 这将停止源并删除与频道的连接。
      /remove     -                                 "
      /list       - 显示所有 rss->evennia 映射

    示例:
      rss2chan rsschan = http://code.google.com/feeds/p/evennia/updates/basic

    这将创建一个 RSS 阅读器，连接到给定的 RSS 源 URL。更新
    将作为标题和新闻链接回显到给定频道。更新速率
    在 settings 中使用 RSS_UPDATE_INTERVAL 变量设置（默认每 10 分钟）。

    断开连接时，你需要再次提供频道和 URL 以便唯一标识连接。
    """

    key = "rss2chan"
    switch_options = ("disconnect", "remove", "list")
    locks = "cmd:serversetting(RSS_ENABLED) and pperm(Developer)"
    help_category = "通讯"


class CmdGrapevine2Chan(DefaultCmdGrapevine2Chan):
    """
    将 Evennia 频道链接到外部 Grapevine 频道

    用法:
      grapevine2chan[/开关] <evennia频道> = <grapevine频道>
      grapevine2chan/disconnect <连接 #id>

    开关:
        /list     - (或无开关): 显示现有的 grapevine <-> Evennia
                    映射和可用的 grapevine 频道
        /remove   - disconnect 的别名
        /delete   - disconnect 的别名

    示例:
        grapevine2chan mygrapevine = gossip

    这将创建游戏内 Evennia 频道和外部 Grapevine 频道之间的链接。
    游戏必须在 Grapevine 网络上注册（在 https://grapevine.haus 注册）
    并且 GRAPEVINE_* 认证信息必须添加到游戏设置中。
    """

    key = "grapevine2chan"
    switch_options = ("disconnect", "remove", "delete", "list")
    locks = "cmd:serversetting(GRAPEVINE_ENABLED) and pperm(Developer)"
    help_category = "通讯"


class CmdDiscord2Chan(DefaultCmdDiscord2Chan):
    """
    将 Evennia 频道链接到外部 Discord 频道

    用法:
      discord2chan[/开关]
      discord2chan[/开关] <evennia频道> [= <discord频道ID>]

    开关:
        /list    - (或无开关) 显示现有的 Evennia <-> Discord 链接
        /remove  - 按链接 ID 删除现有链接
        /delete  - remove 的别名
        /guild   - 切换 Discord 服务器标签开/关
        /channel - 切换 Evennia/Discord 频道标签开/关
        /start   - 告诉机器人启动，以防它失去连接

    示例:
        discord2chan mydiscord = 555555555555555

    这将创建游戏内 Evennia 频道和外部 Discord 频道之间的链接。
    你必须拥有有效的 Discord 机器人应用程序
    ( https://discord.com/developers/applications ) 并且你的 DISCORD_BOT_TOKEN
    必须添加到设置中。（请将其放在 secret_settings 中！）
    """

    key = "discord2chan"
    aliases = ("discord",)
    switch_options = (
        "channel",
        "delete",
        "guild",
        "list",
        "remove",
        "start",
    )
    locks = "cmd:serversetting(DISCORD_ENABLED) and pperm(Developer)"
    help_category = "通讯"
