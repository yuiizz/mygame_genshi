from dialog import SysBaseDialog


class InstanceTask1BeginDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("有野猪！旅行者快解决它们！")
        text_name_list.append("提示")
        text_list.append("消灭15只野猪")

        super(InstanceTask1BeginDialog, self).__init__(text_list, text_name_list, font)


class InstanceTask1EndDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []


        super(InstanceTask1EndDialog, self).__init__(text_list, text_name_list, font)


class InstanceTaskFailDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("提示")
        text_list.append("按任意键重来 ")

        super(InstanceTaskFailDialog, self).__init__(text_list, text_name_list, font)


class InstanceTaskDialog1(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("提示")
        text_list.append("野猪靠近你会持续掉血")

        super(InstanceTaskDialog1, self).__init__(text_list, text_name_list, font)
