"""
汉化的批处理命令
"""

from evennia.commands.default.batchprocess import (
    CmdBatchCommands as DefaultCmdBatchCommands,
)


class CmdBatchCommands(DefaultCmdBatchCommands):
    """
    执行批处理命令文件

    用法:
      batch[/switch] <文件路径>

    开关:
      dry - 干运行，不实际执行命令
      echo - 显示执行的命令

    示例:
      batch myscript
      batch/dry myscript
      batch/echo myscript

    执行一个批处理命令文件。批处理文件是包含多条命令的文本文件，
    每行一条命令。这可以用于自动化建造、测试等任务。

    批处理文件应该放在 game目录/batch/ 下。
    """

    key = "batchcommands"
    aliases = ["batch", "批处理"]
    switch_options = ("dry", "echo")
    locks = "cmd:perm(batch) or perm(Builder)"
    help_category = "建造"
