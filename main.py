from plyer import notification

def notifyMe(title, message):
    notification.notify(
        title = title,
        message = message,
        timeout = 10,
        app_icon = "covid.ico"
    )

if __name__ == "__main__":
    notifyMe("JAK Covid-19 Notification Prog", "Lets Stop This Hell Freaking Covid-19 Together!!")
