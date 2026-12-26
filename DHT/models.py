from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from django.core.mail import send_mail
import telebot

class Dht11(models.Model):
    temperature = models.FloatField()
    humidity = models.FloatField()
    date = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f'{self.temperature} °C / {self.humidity} %'


@receiver(post_save, sender=Dht11)
def alert_on_high_temp(sender, instance, created, **kwargs):
    if not created:
        return

    temperature = instance.temperature
    print("ALERT CHECK temp =", temperature)

    if temperature > 25:   # ou > 10 pour tester
        message = f"Alerte ! Température = {temperature} °C"

        # Gmail
        try:
            send_mail(
                subject="Alerte Temperature",
                message=message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=["zinebtalhaoui0@gmail.com"],
                fail_silently=False,
            )
            print("Email envoyé")
        except Exception as e:
            print("Erreur Gmail:", e)

        # Telegram
        try:
            bot = telebot.TeleBot(settings.TELEGRAM_TOKEN)
            bot.send_message(settings.TELEGRAM_CHAT_ID, message)
            print("Telegram envoyé")
        except Exception as e:
            print("Erreur Telegram:", e)
class Incident(models.Model):
    date_debut = models.DateTimeField()
    date_fin = models.DateTimeField()
    compteur = models.IntegerField(default=0)
    temperature_max = models.FloatField(default=0)

    accuse_op1 = models.BooleanField(default=False)
    commentaire_op1 = models.TextField(blank=True, default="")

    accuse_op2 = models.BooleanField(default=False)
    commentaire_op2 = models.TextField(blank=True, default="")

    accuse_op3 = models.BooleanField(default=False)
    commentaire_op3 = models.TextField(blank=True, default="")

    def __str__(self):
        return f"Incident {self.date_debut} - {self.compteur} alertes"