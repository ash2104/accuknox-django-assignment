from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import TestModel


@receiver(post_save, sender=TestModel)
def test_signal(sender, instance, **kwargs):
    print("Inside Signal")
    print("Transaction Active:", transaction.get_connection().in_atomic_block)