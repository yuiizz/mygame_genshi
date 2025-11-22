from dialog import SysBaseDialog


class XiaoTask1BeginDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("那不是魈嘛，旅行者我们去看一下")
        text_name_list.append("魈")
        text_list.append("别靠近我！")
        text_name_list.append("派蒙")
        text_list.append("呜哇哇啊！旅行者快阻止他")

        super(XiaoTask1BeginDialog, self).__init__(text_list, text_name_list, font)


class XiaoTask1EndDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("温迪可能有办法消除魈身上的业障，我们把他送到卖唱的哪儿吧！")

        super(XiaoTask1EndDialog, self).__init__(text_list, text_name_list, font)


class XiaoTaskFailDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("")
        text_list.append("菜就多练")

        super(XiaoTaskFailDialog, self).__init__(text_list, text_name_list, font)


class XiaoDialog1(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []

        super(XiaoDialog1, self).__init__(text_list, text_name_list, font)
