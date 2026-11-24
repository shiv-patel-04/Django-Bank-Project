from django.db import models


class Account(models.Model):
    account_holder = models.CharField(max_length=100)
    balance = models.FloatField(default=0)

    card_number = models.CharField(
        max_length=4,
        unique=True,
        null=True,
        blank=True
    )

    pin_hash = models.CharField(max_length=128, blank=True, default='')