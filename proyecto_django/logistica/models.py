from django.db import models


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=50)
    ciudad = models.CharField(max_length=50)
    contacto = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)
    unidad = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


class BandaTransportadora(models.Model):
    nombre = models.CharField(max_length=50)
    ubicacion = models.CharField(max_length=100)
    estado = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre


class Recepcion(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE
    )

    banda = models.ForeignKey(
        BandaTransportadora,
        on_delete=models.CASCADE
    )

    fecha = models.DateTimeField(auto_now_add=True)
    peso_kg = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    cantidad_bultos = models.IntegerField()


    def __str__(self):
        return f"{self.producto} - {self.peso_kg} kg"



class SensorIT(models.Model):
    recepcion = models.OneToOneField(
        Recepcion,
        on_delete=models.CASCADE
    )

    peso_detectado = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    cantidad_detectada = models.IntegerField()

    estado = models.CharField(
        max_length=30
    )


    def __str__(self):
        return self.estado

# Create your models here.
