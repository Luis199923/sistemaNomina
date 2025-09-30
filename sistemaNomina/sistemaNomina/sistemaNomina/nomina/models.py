from django.db import models
from decimal import Decimal, ROUND_HALF_UP


class Empleado(models.Model):
    cedula = models.CharField(max_length=10, unique=True)
    nombre = models.CharField(max_length=100)
    sueldo = models.DecimalField(max_digits=8, decimal_places=2)
    departamento = models.CharField(max_length=50)
    cargo = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


class Nomina(models.Model):
    aniomes = models.CharField(max_length=6, help_text="Formato: AAAAMM (ejemplo: 202401)")
    tot_ing = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    tot_des = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    neto = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))

    def __str__(self):
        return f"Nómina {self.aniomes}"


class NominaDetalle(models.Model):
    nomina = models.ForeignKey(Nomina, on_delete=models.CASCADE)
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    sueldo = models.DecimalField(max_digits=8, decimal_places=2)
    bono = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    tot_ing = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    iess = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    prestamo = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    tot_des = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    neto = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))

    def save(self, *args, **kwargs):
        # Calcular totales del detalle antes de guardar
        self.tot_ing = (self.sueldo or Decimal('0')) + (self.bono or Decimal('0'))

        # Usar Decimal en lugar de float
        self.iess = (self.sueldo or Decimal('0')) * Decimal('0.0945')
        # Redondear a 2 decimales
        self.iess = self.iess.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        self.tot_des = self.iess + (self.prestamo or Decimal('0'))
        self.neto = self.tot_ing - self.tot_des

        super().save(*args, **kwargs)

        # Recalcular totales de la nómina automáticamente
        detalles = NominaDetalle.objects.filter(nomina=self.nomina)
        self.nomina.tot_ing = sum((d.tot_ing or Decimal('0')) for d in detalles)
        self.nomina.tot_des = sum((d.tot_des or Decimal('0')) for d in detalles)
        self.nomina.neto = self.nomina.tot_ing - self.nomina.tot_des
        self.nomina.save()

    def __str__(self):
        return f"Detalle - {self.empleado.nombre} en {self.nomina.aniomes}"
