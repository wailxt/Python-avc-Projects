from datetime import datetime


class Notification:
    def __init__(self, id_notification, destinataire, message):
        self.id = id_notification
        self.destinataire = destinataire
        self.message = message
        self.date = datetime.now()
        self.lue = False

    def marquer_lue(self):
        self.lue = True
