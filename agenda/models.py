from django.db import models
from core.models import BaseModel
from cadastros.models import Aluno, Instrutor, Locais
from django.core.exceptions import ValidationError

# Create your models here.

class Aula(BaseModel):
    nome = models.CharField(max_length=120)
    instrutor = models.ForeignKey(Instrutor, on_delete=models.PROTECT)
    local = models.ForeignKey(Locais, on_delete=models.PROTECT)
    inicio = models.DateTimeField()
    fim = models.DateTimeField()
    capacidade_maxima = models.PositiveIntegerField()

    class Meta:
        ordering = ['inicio']

    def clean(self):
        super().clean()

        # Garante que local e capacidade_maxima foram informados antes de comparar
        if self.local_id and self.capacidade_maxima is not None:
            if self.capacidade_maxima > self.local.capacidade_padrao:
                raise ValidationError({
                    'capacidade_maxima': (
                        f"A capacidade máxima ({self.capacidade_maxima}) não pode ser maior "
                        f"que a capacidade padrão do local ({self.local .capacidade_padrao})."
                    )
                })

        if self.fim and self.inicio and self.fim <= self.inicio:
            raise ValidationError({
                'fim': "O horário de término deve ser maior que o de início."
            })

        # Validação de conflito de espaço ou instrutor (apenas se datas e vínculos existirem)
        if self.inicio and self.fim and self.espaco_id and self.instrutor_id:
            conflitos = Aula.objects.filter(
                ativo=True,
                inicio__lt=self.fim, # lt = less than (menor que): o início da outra aula é antes do fim desta
                fim__gt=self.inicio, # gt = greater than (maior que): o fim da outra aula é depois do início desta
            ).exclude(pk=self.pk)

            if conflitos.filter(local=self.local).exists():
                raise ValidationError({
                    'local': "Este local já está ocupado nesse horário."
                })

            if conflitos.filter(instrutor=self.instrutor).exists():
                raise ValidationError({
                    'instrutor': "Este instrutor já tem outra aula nesse horário."
                })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nome} - {self.inicio:%d/%m %H:%M}"


class Inscricao(BaseModel):
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE, related_name='inscricoes')
    aluno = models.ForeignKey(Aluno, on_delete=models.PROTECT)

    class Meta:
        unique_together = ('aula', 'aluno')  # Impede inscrever o mesmo aluno 2x na mesma aula

    def clean(self):
        # Valida apenas na criação de uma nova inscrição
        if not self.pk:
            if not self.aluno.ativo:
                raise ValidationError("Não é possível inscrever um aluno desativado.")

            total_inscritos = self.aula.inscricoes.filter(ativo=True).count()
            if total_inscritos >= self.aula.capacidade_maxima:
                raise ValidationError("Esta aula já atingiu a capacidade máxima.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.aluno.nome} em {self.aula}"
