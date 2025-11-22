from dialog import SysBaseDialog


class WindyXiaoBeginDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("喂，温迪，我们把天空之琴带回来了")
        text_name_list.append("派蒙")
        text_list.append("喂，温迪，我们把天空之琴带回来了")
        text_name_list.append("派蒙")
        text_list.append("还有魈，他身上的业障太重了，你有什么办法吗？")
        text_name_list.append("温迪")
        text_list.append("交给我吧")

        super(WindyXiaoBeginDialog, self).__init__(text_list, text_name_list, font)


class WindyXiaoEndDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("魈")
        text_list.append("我，这是在哪里")
        text_name_list.append("派蒙")
        text_list.append("魈，你醒啦。你刚才失控了，多亏了温迪你才醒过来了")
        text_name_list.append("魈")
        text_list.append("是这样么")
        text_name_list.append("温迪")
        text_list.append("动身吧，旅行者，异世的诗篇还在等着我们呢")

        super(WindyXiaoEndDialog, self).__init__(text_list, text_name_list, font)


class WindyDialog1(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        super(WindyDialog1, self).__init__(text_list, text_name_list, font)
