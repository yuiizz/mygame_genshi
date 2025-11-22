from dialog import SysBaseDialog


class OneTask1BeginDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("看来需要某种方式才能拿到天空之琴")

        super(OneTask1BeginDialog, self).__init__(text_list, text_name_list, font)


class OneDeTask1EndDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("还是我比较聪明嘛。")

        super(OneDeTask1EndDialog, self).__init__(text_list, text_name_list, font)


class OneTaskFailDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("换一种方法吧。")

        super(OneTaskFailDialog, self).__init__(text_list, text_name_list, font)


class OneDialog1(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []

        super(OneDialog1, self).__init__(text_list, text_name_list, font)


class OneWinDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("终于拿到了，我们快去找温迪。")

        super(OneWinDialog, self).__init__(text_list, text_name_list, font)
