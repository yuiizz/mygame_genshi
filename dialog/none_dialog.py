from dialog import SysBaseDialog


class NoneDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []

        super(NoneDialog, self).__init__(text_list, text_name_list, font)