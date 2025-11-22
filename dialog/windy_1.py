from dialog import SysBaseDialog


class WindyTask1BeginDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("温迪")
        text_list.append("你好，我是风神巴巴托斯，其实我一直在守护蒙德")
        text_name_list.append("温迪")
        text_list.append("我的神器——天空之琴被夺走了，无法施展神力。")
        text_name_list.append("温迪")
        text_list.append("现在只需要你转账给我50000摩拉，就可以解封神器，助我重新取回神力。")
        text_name_list.append("温迪")
        text_list.append("事成之后我封你为西风骑士团总教头，率领十万西风骑士。")
        text_name_list.append("派蒙")
        text_list.append("你刚刚说，有埋藏着神器？！。")
        text_name_list.append("荧")
        text_list.append("“警察叔叔吗，我要通报，对，是个自称巴巴托斯的。。。。”")
        text_name_list.append("温迪")
        text_list.append("有内鬼，交易取消。")

        super(WindyTask1BeginDialog, self).__init__(text_list, text_name_list, font)


class WindyTask1EndDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("诶！他一下就不见了，难道他真是风神吗")

        super(WindyTask1EndDialog, self).__init__(text_list, text_name_list, font)


class WindyTaskFailDialog(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("爱琳")
        text_list.append("这样也不行嘛？")

        super(WindyTaskFailDialog, self).__init__(text_list, text_name_list, font)


class WindyDialog1(SysBaseDialog):
    def __init__(self, font):
        text_list = []
        text_name_list = []
        text_name_list.append("派蒙")
        text_list.append("你醒啦？我的名字叫派蒙，我可以为你做这个世界的向导")
        text_name_list.append("荧")
        text_list.append("太好了！初次见面。我的名字是荧")

        super(WindyDialog1, self).__init__(text_list, text_name_list, font)
