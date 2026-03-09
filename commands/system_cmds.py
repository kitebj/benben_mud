"""
汉化的系统命令
"""

from evennia.commands.default.system import (
    CmdReload as DefaultCmdReload,
    CmdReset as DefaultCmdReset,
    CmdShutdown as DefaultCmdShutdown,
    CmdPy as DefaultCmdPy,
    CmdAccounts as DefaultCmdAccounts,
    CmdService as DefaultCmdService,
    CmdAbout as DefaultCmdAbout,
    CmdTime as DefaultCmdTime,
    CmdServerLoad as DefaultCmdServerLoad,
    CmdTickers as DefaultCmdTickers,
    CmdTasks as DefaultCmdTasks,
)
from evennia.commands.default.building import (
    CmdObjects as DefaultCmdObjects,
    CmdScripts as DefaultCmdScripts,
)


class CmdReload(DefaultCmdReload):
    """
    重新加载服务器

    用法:
      reload [原因]
      重载 [原因]

    这将重新启动服务器。Portal 不受影响。
    非持久脚本将在重载后保留（使用 reset 清除），
    并且 at_reload() 钩子将被调用。
    """

    key = "reload"
    aliases = ["@reload", "restart", "@restart", "重载"]
    locks = "cmd:perm(reload) or perm(Developer)"
    help_category = "系统"


class CmdReset(DefaultCmdReset):
    """
    重置并重启服务器

    用法:
      reset
      重置

    注意:
      对于正常更新，建议使用 reload 而不是此命令。
      使用 shutdown 完全停止所有服务。

    这将模拟 Evennia 服务器组件的冷重启。
    与 shutdown 的区别在于服务器将自动重启，
    并且不会影响 Portal，因此不会断开用户连接。
    但与 reload 不同的是，所有关闭钩子将被调用，
    任何非数据库保存的脚本、ndb 属性、cmdsets 等将被清除。
    """

    key = "reset"
    aliases = ["@reset", "重置"]
    locks = "cmd:perm(reload) or perm(Developer)"
    help_category = "系统"


class CmdShutdown(DefaultCmdShutdown):
    """
    完全停止服务器

    用法:
      shutdown [公告]
      关闭 [公告]

    优雅地关闭服务器和 Portal。
    """

    key = "shutdown"
    aliases = ["@shutdown", "关闭"]
    locks = "cmd:perm(shutdown) or perm(Developer)"
    help_category = "系统"


class CmdPy(DefaultCmdPy):
    """
    执行 Python 代码

    用法:
      py <代码>
      py/edit
      py/time <代码>
      py/clientraw <代码>

    开关:
      time - 测量代码执行时间
      clientraw - 关闭客户端特定的转义
      edit - 打开代码编辑器

    示例:
      py self.msg("Hello!")
      py self.location.contents
      py [o.key for o in self.location.contents]

    在服务器上执行 Python 代码。这对于调试和测试很有用。
    使用 py/edit 打开一个代码编辑器。
    """

    key = "py"
    aliases = ["@py", "!", "python"]
    switch_options = ("time", "clientraw", "edit", "noecho")
    locks = "cmd:perm(py) or perm(Developer)"
    help_category = "系统"


class CmdAccounts(DefaultCmdAccounts):
    """
    管理注册账户

    用法:
      accounts [数量]
      accounts/delete <名称或#id> [: 原因]
      账户 [数量]
      账户/删除 <名称> [: 原因]

    开关:
      delete - 从服务器删除账户

    默认情况下，列出游戏中注册账户的统计信息。
    它将列出最新注册的 <数量> 个账户。
    如果没有给出，<数量> 默认为 10。
    """

    key = "accounts"
    aliases = ["@accounts", "@account", "账户"]
    switch_options = ("delete",)
    locks = "cmd:perm(listaccounts) or perm(Admin)"
    help_category = "系统"


class CmdService(DefaultCmdService):
    """
    管理系统服务

    用法:
      service[/开关] <服务>
      服务[/开关] <服务>

    开关:
      list   - 显示所有可用服务（默认）
      start  - 激活或重新激活服务
      stop   - 停止/停用服务（通常可以重新启动）
      delete - 尝试永久删除服务

    服务管理系统。允许列出、启动和停止服务。
    如果没有给出开关，将列出服务。注意，要操作服务，
    你必须提供列表中给出的完整（绿色或红色）名称。
    """

    key = "service"
    aliases = ["@service", "@services", "服务"]
    switch_options = ("list", "start", "stop", "delete")
    locks = "cmd:perm(service) or perm(Developer)"
    help_category = "系统"


class CmdAbout(DefaultCmdAbout):
    """
    显示 Evennia 信息

    用法:
      about
      关于

    显示关于游戏引擎的信息。
    """

    key = "about"
    aliases = ["@about", "@version", "关于"]
    locks = "cmd:all()"
    help_category = "系统"


class CmdTime(DefaultCmdTime):
    """
    显示服务器时间统计

    用法:
      time
      时间

    列出服务器时间统计，如运行时间和当前时间戳。
    """

    key = "time"
    aliases = ["@time", "@uptime", "时间"]
    locks = "cmd:perm(time) or perm(Player)"
    help_category = "系统"


class CmdServerLoad(DefaultCmdServerLoad):
    """
    显示服务器负载和内存统计

    用法:
       server[/mem]
       服务器[/内存]

    开关:
        mem - 仅返回当前内存使用情况的字符串
        flushmem - 刷新 idmapper 缓存

    此命令显示服务器负载统计和动态内存使用情况。
    它还允许刷新已访问数据库对象的缓存。
    """

    key = "server"
    aliases = ["@server", "@serverload", "服务器"]
    switch_options = ("mem", "flushmem")
    locks = "cmd:perm(list) or perm(Developer)"
    help_category = "系统"


class CmdTickers(DefaultCmdTickers):
    """
    查看运行中的 tickers

    用法:
      tickers
      定时器

    注意: Tickers 是在 Python 代码中使用 TickerHandler 创建、
    停止和操作的。这只是一个方便的功能，用于检查当前状态。
    """

    key = "tickers"
    aliases = ["@tickers", "定时器"]
    help_category = "系统"
    locks = "cmd:perm(tickers) or perm(Builder)"


class CmdTasks(DefaultCmdTasks):
    """
    显示或终止活动任务（延迟）。

    用法:
        tasks[/开关] [任务ID或函数名]
        任务[/开关] [任务ID或函数名]

    开关:
        pause   - 暂停任务的回调。
        unpause - 处理自调用 pause() 以来进行的所有回调。
        do_task - 执行任务（调用其回调）。
        call    - 调用此任务的回调。
        remove  - 在不执行的情况下删除任务。
        cancel  - 停止任务自动执行。

    注意:
        任务是一种单次使用的方法，用于延迟函数调用。
        调用是在代码中使用 `evennia.utils.delay` 创建的。
        有关帮助，请参阅文档。

        默认情况下，被取消且从未调用的任务在一分钟后清理。

    示例:
        - `tasks/cancel move_callback` - 取消来自 slow_exit contrib 的所有移动延迟。
            在此示例中，slow exits 使用 `utils.delay(move_delay, move_callback)` 创建其任务
        - `tasks/cancel 2` - 取消任务 id 2。
    """

    key = "tasks"
    aliases = ["@tasks", "@delays", "@task", "任务"]
    switch_options = ("pause", "unpause", "do_task", "call", "remove", "cancel")
    locks = "perm(Developer)"
    help_category = "系统"


class CmdObjects(DefaultCmdObjects):
    """
    显示对象统计信息

    用法:
      objects
      对象

    显示游戏中对象的统计信息，包括类型分布和最近创建的对象。
    """

    key = "objects"
    aliases = ["@objects", "对象"]
    locks = "cmd:perm(list) or perm(Developer)"
    help_category = "系统"


class CmdScripts(DefaultCmdScripts):
    """
    管理脚本

    用法:
      scripts
      scripts/start <脚本路径>
      scripts/stop <脚本>
      scripts/delete <脚本>

    开关:
      start - 启动新脚本
      stop - 停止脚本
      delete - 删除脚本

    列出和管理游戏中的脚本。脚本是可以附加到对象或全局运行的定时任务。
    """

    key = "scripts"
    aliases = ["@scripts", "脚本"]
    switch_options = ("start", "stop", "delete")
    locks = "cmd:perm(scripts) or perm(Developer)"
    help_category = "系统"
