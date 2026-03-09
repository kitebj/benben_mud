"""
汉化的 Help 命令
"""

from evennia.commands.default.help import CmdHelp as DefaultCmdHelp
from evennia.utils.utils import dedent


class CmdHelp(DefaultCmdHelp):
    """
    获取帮助信息

    用法:
      help
      help <主题、命令或分类>
      help <主题>/<子主题>
      help <主题>/<子主题>/<子子主题> ...

    单独使用 'help' 命令可以查看所有帮助主题的索引，按分类组织。
    一些大型主题可能提供额外的子主题。
    """

    key = "help"
    aliases = ["?", "帮助"]
    locks = "cmd:all()"
    arg_regex = r"\s|$"
    help_category = "通用"

    # 颜色设置
    index_type_separator_clr = "|w"
    index_category_clr = "|W"
    index_topic_clr = "|G"

    # 建议的匹配阈值和数量
    suggestion_cutoff = 0.6
    suggestion_maxnum = 5

    # 子主题分隔符
    subtopic_separator_char = r"/"

    def format_help_entry(
        self,
        topic="",
        help_text="",
        aliases=None,
        suggested=None,
        subtopics=None,
        click_topics=True,
    ):
        """格式化帮助条目显示"""
        separator = "|C" + "-" * self.client_width() + "|n"
        start = f"{separator}\n"

        if topic:
            title = f"|C关于 |w{topic}|C 的帮助|n"
        else:
            title = "|r未找到帮助|n"

        if aliases:
            aliases_str = " |C(别名: {}|C)|n".format("|C,|n ".join(f"|w{ali}|n" for ali in aliases))
        else:
            aliases_str = ""

        help_text = "\n" + dedent(help_text.strip("\n")) if help_text else ""

        if subtopics:
            if click_topics:
                subtopics = [
                    f"|lchelp {topic}/{subtop}|lt|w{topic}/{subtop}|n|le" for subtop in subtopics
                ]
            else:
                subtopics = [f"|w{topic}/{subtop}|n" for subtop in subtopics]
            subtopics_str = "\n|C子主题:|n\n  {}".format(
                "\n  ".join(subtopics)
            )
        else:
            subtopics_str = ""

        if suggested:
            if click_topics:
                suggested = [f"|lchelp {sugg}|lt|w{sugg}|n|le" for sugg in suggested]
            else:
                suggested = [f"|w{sugg}|n" for sugg in suggested]
            suggested_str = "\n|C您是不是想找:|n\n  {}".format(
                "\n  ".join(suggested)
            )
        else:
            suggested_str = ""

        return (
            start
            + f"{title}{aliases_str}\n"
            + separator
            + f"{help_text}"
            + subtopics_str
            + suggested_str
            + f"\n{separator}"
        )

    def format_help_index(
        self,
        cmd_help_topics,
        file_db_help_topics,
        title_lone_category=False,
        click_topics=True,
    ):
        """格式化帮助索引"""
        separator = "|C" + "-" * self.client_width() + "|n"

        output = f"{separator}\n"
        output += "|C帮助主题索引|n\n"
        output += f"{separator}\n\n"

        # 命令帮助
        if cmd_help_topics:
            output += "|W命令:|n\n"
            for category, topics in sorted(cmd_help_topics.items()):
                output += f"  |w{category}|n: {', '.join(sorted(topics))}\n"
            output += "\n"

        # 数据库/文件帮助
        if file_db_help_topics:
            output += "|W其他帮助主题:|n\n"
            for category, topics in sorted(file_db_help_topics.items()):
                output += f"  |w{category}|n: {', '.join(sorted(topics))}\n"
            output += "\n"

        output += f"{separator}\n"
        output += "使用 |whelp <主题>|n 查看详细信息\n"
        output += separator

        return output

    def func(self):
        """执行 help 命令"""
        caller = self.caller
        query, subtopics, cmdset = self.topic, self.subtopics, self.cmdset
        clickable_topics = self.clickable_topics

        if not query:
            # 列出所有帮助主题
            cmd_help_topics, db_help_topics, file_help_topics = self.collect_topics(
                caller, mode="list"
            )

            file_db_help_topics = {**file_help_topics, **db_help_topics}

            from collections import defaultdict
            from itertools import chain

            cmd_help_by_category = defaultdict(list)
            file_db_help_by_category = defaultdict(list)

            key_and_aliases = set(chain(*(cmd._keyaliases for cmd in cmd_help_topics.values())))

            for key, cmd in cmd_help_topics.items():
                key = self.strip_cmd_prefix(key, key_and_aliases)
                cmd_help_by_category[cmd.help_category].append(key)
            for key, entry in file_db_help_topics.items():
                file_db_help_by_category[entry.help_category].append(key)

            output = self.format_help_index(
                cmd_help_by_category, file_db_help_by_category, click_topics=clickable_topics
            )
            self.msg_help(output)
            return

        # 搜索特定主题
        cmd_help_topics, db_help_topics, file_help_topics = self.collect_topics(
            caller, mode="query"
        )

        from itertools import chain
        from evennia.commands.default.help import HelpCategory
        from evennia.utils.utils import inherits_from

        file_db_help_topics = {**file_help_topics, **db_help_topics}
        all_topics = {**file_db_help_topics, **cmd_help_topics}

        all_categories = list(
            set(HelpCategory(topic.help_category) for topic in all_topics.values())
        )

        entries = list(all_topics.values()) + all_categories

        key_and_aliases = set(chain(*(cmd._keyaliases for cmd in cmd_help_topics.values())))

        match, suggestions = self.do_search(query, entries)

        if not match:
            # 未找到匹配
            help_text = f"没有找到与 '{query}' 匹配的帮助主题。"

            if not suggestions:
                search_fields = [{"field_name": "text", "boost": 1}]
                for match_query in [query, f"{query}*", f"*{query}"]:
                    _, suggestions = self.do_search(
                        match_query,
                        entries,
                        search_fields=search_fields,
                    )
                    if suggestions:
                        help_text += "\n... 但在以下建议的帮助文本中找到了匹配内容。"
                        suggestions = [
                            self.strip_cmd_prefix(sugg, key_and_aliases) for sugg in suggestions
                        ]
                        break

            output = self.format_help_entry(
                topic=None,
                help_text=help_text,
                suggested=suggestions,
                click_topics=clickable_topics,
            )
            self.msg_help(output)
            return

        if isinstance(match, HelpCategory):
            category = match.key
            category_lower = category.lower()
            cmds_in_category = [
                key for key, cmd in cmd_help_topics.items() if category_lower == cmd.help_category
            ]
            topics_in_category = [
                key
                for key, topic in file_db_help_topics.items()
                if category_lower == topic.help_category
            ]
            output = self.format_help_index(
                {category: cmds_in_category},
                {category: topics_in_category},
                title_lone_category=True,
                click_topics=clickable_topics,
            )
            self.msg_help(output)
            return

        if inherits_from(match, "evennia.commands.command.Command"):
            topic = match.key
            help_text = match.get_help(caller, cmdset)
            aliases = match.aliases
            suggested = suggestions[1:]
        else:
            topic = match.key
            help_text = match.entrytext
            aliases = match.aliases if isinstance(match.aliases, list) else match.aliases.all()
            suggested = suggestions[1:]

        from evennia.help.utils import parse_entry_for_subcategories

        subtopic_map = parse_entry_for_subcategories(help_text)
        help_text = subtopic_map[None]
        subtopic_index = [subtopic for subtopic in subtopic_map if subtopic is not None]

        if subtopics:
            for subtopic_query in subtopics:
                if subtopic_query not in subtopic_map:
                    fuzzy_match = False
                    for key in subtopic_map:
                        if key and key.startswith(subtopic_query):
                            subtopic_query = key
                            fuzzy_match = True
                            break

                    if not fuzzy_match:
                        for key in subtopic_map:
                            if key and subtopic_query in key:
                                subtopic_query = key
                                fuzzy_match = True
                                break

                    if not fuzzy_match:
                        checked_topic = topic + f"{self.subtopic_separator_char}{subtopic_query}"
                        output = self.format_help_entry(
                            topic=topic,
                            help_text=f"未找到 '{checked_topic}' 的帮助条目",
                            subtopics=subtopic_index,
                            click_topics=clickable_topics,
                        )
                        self.msg_help(output)
                        return

                subtopic_map = subtopic_map.pop(subtopic_query)
                subtopic_index = [subtopic for subtopic in subtopic_map if subtopic is not None]
                topic = topic + f"{self.subtopic_separator_char}{subtopic_query}"

            help_text = subtopic_map[None]

        topic = self.strip_cmd_prefix(topic, key_and_aliases)
        if subtopics:
            aliases = None
        else:
            aliases = [self.strip_cmd_prefix(alias, key_and_aliases) for alias in aliases]
        suggested = [self.strip_cmd_prefix(sugg, key_and_aliases) for sugg in suggested]

        output = self.format_help_entry(
            topic=topic,
            help_text=help_text,
            aliases=aliases,
            subtopics=subtopic_index,
            suggested=suggested,
            click_topics=clickable_topics,
        )

        self.msg_help(output)
