from dialog import SysBaseDialog


class MengDeTask1BeginDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("喂！你知道天空之琴吗")
        text_name_list.append("爱琳")
        text_list.append("怎么才能同时打碎这些木桩呢？")
        text_name_list.append("荧")
        text_list.append("看起来他很专注")
        text_name_list.append("派蒙")
        text_list.append("旅行者，到你展现实力的时候了")

        super(MengDeTask1BeginDialog, self).__init__(text_list, text_name_list, font)


class MengDeTask1EndDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("爱琳")
        text_list.append("原来是这样的，太神奇了！")
        text_name_list.append("爱琳")
        text_list.append("据说现在天空之琴掉落在野外了")
        text_name_list.append("派蒙")
        text_list.append("那我们快去吧")
        text_name_list.append("提示")
        text_list.append("（使用传送锚点）")
        super(MengDeTask1EndDialog, self).__init__(text_list, text_name_list, font)


class MengDeTaskFailDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("爱琳")
        text_list.append("这样也不行嘛？")

        super(MengDeTaskFailDialog, self).__init__(text_list, text_name_list, font)


class MengDePaimonDialog1(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("你醒啦？我的名字叫派蒙，我可以为你做这个世界的向导")
        text_name_list.append("荧")
        text_list.append("太好了！初次见面。我的名字是荧")

        super(MengDePaimonDialog1, self).__init__(text_list, text_name_list, font)
