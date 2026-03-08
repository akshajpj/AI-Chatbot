
# Create your models here.
from django.db import models


class Chatbot(models.Model):
    chatbot_id = models.AutoField(primary_key=True)
    message = models.CharField(max_length=5000, blank=True, null=True)
    reply = models.CharField(max_length=5000, blank=True, null=True)

    class Meta:
        db_table = 'chatbot'