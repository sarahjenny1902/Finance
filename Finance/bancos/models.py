from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Banco(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             related_name='bancos')
    codigo = models.CharField(max_length=3)
    nome = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nome', 'codigo']
        verbose_name = 'Banco'
        verbose_name_plural = 'Bancos'

    def __str__(self):
        return f"{self.codigo} - {self.nome}"


# Create your models here.
