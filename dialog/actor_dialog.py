from dialog import ActorBaseDialog


class JianJunDialog(ActorBaseDialog):
    def __init__(self, jian_jun,font):
        dialog_test_list = ["建军：小朋友， 这里很危险，;你快离开吧？",
                            "小铁：我是来这里找土地的。",
                            "建军：土豆那里去去挖。 ", "小铁：一挖一麻袋。 ",
                            "建军： 小同志，见到你太好了;" +
                            "请1天内带话通知， 撤离村庄。"]
        super(JianJunDialog, self).__init__(jian_jun, dialog_test_list,font)


class TieTouDialog(ActorBaseDialog):
    def __init__(self, tie_tou,font):
        dialog_test_list = ["铁头：小朋友， 这里很危险，你快离开吧？",
                            "小铁：我是来这里找土地的。",
                            "铁头：土豆那里去去挖。",
                            "小铁：一挖一麻袋。",
                            "铁头：小同志，见到你太好了， 有什么消息。",
                            "小铁：建军通知大家尽快撤离， 有危险。"]
        super(TieTouDialog, self).__init__(tie_tou, dialog_test_list,font)