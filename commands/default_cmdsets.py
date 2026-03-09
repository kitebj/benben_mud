"""
Command sets

All commands in the game must be grouped in a cmdset.  A given command
can be part of any number of cmdsets and cmdsets can be added/removed
and merged onto entities at runtime.

To create new commands to populate the cmdset, see
`commands/command.py`.

This module wraps the default command sets of Evennia; overloads them
to add/remove commands from the default lineup. You can create your
own cmdsets by inheriting from them or directly from `evennia.CmdSet`.

"""

from evennia import default_cmds

# 导入汉化的帮助命令
from commands.help_cmds import CmdHelp

# 导入汉化的批处理命令
from commands.batchcommands_cmds import CmdBatchCommands

# 导入汉化的通用命令
from commands.general_cmds import (
    CmdHome,
    CmdLook,
    CmdNick,
    CmdInventory,
    CmdGet,
    CmdDrop,
    CmdGive,
    CmdSetDesc,
    CmdSay,
    CmdWhisper,
    CmdPose,
    CmdAccess,
)

# 导入汉化的建造命令
from commands.building_cmds import (
    CmdSetObjAlias,
    CmdCopy,
    CmdCpAttr,
    CmdMvAttr,
    CmdCreate,
    CmdDesc,
    CmdDestroy,
    CmdDig,
    CmdTunnel,
    CmdLink,
    CmdUnLink,
    CmdSetHome,
    CmdListCmdSets,
    CmdSetHelp,
    CmdName,
    CmdOpen,
    CmdSetAttribute,
    CmdTypeclass,
    CmdWipe,
    CmdLock,
    CmdExamine,
    CmdFind,
    CmdTeleport,
    CmdTag,
    CmdSpawn,
)

# 导入汉化的管理命令
from commands.admin_cmds import (
    CmdBoot,
    CmdBan,
    CmdUnban,
    CmdEmit,
    CmdNewPassword,
    CmdPerm,
    CmdWall,
    CmdForce,
)

# 导入汉化的账户命令
from commands.account_cmds import (
    CmdOOCLook,
    CmdCharCreate,
    CmdCharDelete,
    CmdIC,
    CmdOOC,
    CmdSessions,
    CmdWho,
    CmdOption,
    CmdPassword,
    CmdQuit,
    CmdColorTest,
    CmdQuell,
    CmdStyle,
)

# 导入汉化的系统命令
from commands.system_cmds import (
    CmdReload,
    CmdReset,
    CmdShutdown,
    CmdPy,
    CmdAccounts,
    CmdService,
    CmdAbout,
    CmdTime,
    CmdServerLoad,
    CmdTickers,
    CmdTasks,
    CmdObjects,
    CmdScripts,
)

# 导入汉化的通讯命令
from commands.comms_cmds import (
    CmdChannel,
    CmdPage,
    CmdIRC2Chan,
    CmdIRCStatus,
    CmdRSS2Chan,
    CmdGrapevine2Chan,
    CmdDiscord2Chan,
)


class CharacterCmdSet(default_cmds.CharacterCmdSet):
    """
    The `CharacterCmdSet` contains general in-game commands like `look`,
    `get`, etc available on in-game Character objects. It is merged with
    the `AccountCmdSet` when an Account puppets a Character.
    """

    key = "DefaultCharacter"

    def at_cmdset_creation(self):
        """
        Populates the cmdset
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #
        # 汉化的帮助命令
        self.add(CmdHelp())

        # 汉化的通用命令
        self.add(CmdHome())
        self.add(CmdLook())
        self.add(CmdNick())
        self.add(CmdInventory())
        self.add(CmdGet())
        self.add(CmdDrop())
        self.add(CmdGive())
        self.add(CmdSetDesc())
        self.add(CmdSay())
        self.add(CmdWhisper())
        self.add(CmdPose())
        self.add(CmdAccess())

        # 汉化的建造命令
        self.add(CmdSetObjAlias())
        self.add(CmdCopy())
        self.add(CmdCpAttr())
        self.add(CmdMvAttr())
        self.add(CmdCreate())
        self.add(CmdDesc())
        self.add(CmdDestroy())
        self.add(CmdDig())
        self.add(CmdTunnel())
        self.add(CmdLink())
        self.add(CmdUnLink())
        self.add(CmdSetHome())
        self.add(CmdListCmdSets())
        self.add(CmdSetHelp())
        self.add(CmdName())
        self.add(CmdOpen())
        self.add(CmdSetAttribute())
        self.add(CmdTypeclass())
        self.add(CmdWipe())
        self.add(CmdLock())
        self.add(CmdExamine())
        self.add(CmdFind())
        self.add(CmdTeleport())
        self.add(CmdTag())
        self.add(CmdSpawn())

        # 汉化的批处理命令
        self.add(CmdBatchCommands())

        # 汉化的管理命令
        self.add(CmdBoot())
        self.add(CmdBan())
        self.add(CmdUnban())
        self.add(CmdEmit())
        self.add(CmdNewPassword())
        self.add(CmdPerm())
        self.add(CmdWall())
        self.add(CmdForce())

        # 汉化的系统命令（也在 CharacterCmdSet 中添加以覆盖默认）
        self.add(CmdPy())
        self.add(CmdAccounts())
        self.add(CmdService())
        self.add(CmdAbout())
        self.add(CmdTime())
        self.add(CmdServerLoad())
        self.add(CmdTickers())
        self.add(CmdTasks())
        self.add(CmdObjects())
        self.add(CmdScripts())

        # 汉化的通讯命令
        self.add(CmdChannel())
        self.add(CmdPage())


class AccountCmdSet(default_cmds.AccountCmdSet):
    """
    This is the cmdset available to the Account at all times. It is
    combined with the `CharacterCmdSet` when the Account puppets a
    Character. It holds game-account-specific commands, channel
    commands, etc.
    """

    key = "DefaultAccount"

    def at_cmdset_creation(self):
        """
        Populates the cmdset
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #
        # 汉化的账户命令
        self.add(CmdOOCLook())
        self.add(CmdCharCreate())
        self.add(CmdCharDelete())
        self.add(CmdIC())
        self.add(CmdOOC())
        self.add(CmdSessions())
        self.add(CmdWho())
        self.add(CmdOption())
        self.add(CmdPassword())
        self.add(CmdQuit())
        self.add(CmdColorTest())
        self.add(CmdQuell())
        self.add(CmdStyle())

        # 汉化的系统命令
        self.add(CmdReload())
        self.add(CmdReset())
        self.add(CmdShutdown())
        self.add(CmdPy())
        self.add(CmdAccounts())
        self.add(CmdService())
        self.add(CmdAbout())
        self.add(CmdTime())
        self.add(CmdServerLoad())
        self.add(CmdTickers())
        self.add(CmdTasks())
        self.add(CmdObjects())
        self.add(CmdScripts())

        # 汉化的通讯命令（外部服务）
        self.add(CmdIRC2Chan())
        self.add(CmdIRCStatus())
        self.add(CmdRSS2Chan())
        self.add(CmdGrapevine2Chan())
        self.add(CmdDiscord2Chan())


class UnloggedinCmdSet(default_cmds.UnloggedinCmdSet):
    """
    Command set available to the Session before being logged in.  This
    holds commands like creating a new account, logging in, etc.
    """

    key = "DefaultUnloggedin"

    def at_cmdset_creation(self):
        """
        Populates the cmdset
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #


class SessionCmdSet(default_cmds.SessionCmdSet):
    """
    This cmdset is made available on Session level once logged in. It
    is empty by default.
    """

    key = "DefaultSession"

    def at_cmdset_creation(self):
        """
        This is the only method defined in a cmdset, called during
        its creation. It should populate the set with command instances.

        As and example we just add the empty base `Command` object.
        It prints some info.
        """
        super().at_cmdset_creation()
        #
        # any commands you add below will overload the default ones.
        #
