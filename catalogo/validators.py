from decimal import Decimal

from django.core.exceptions import ValidationError


def validar_precio_positivo(value):
    """Valida que un precio comercial sea estrictamente mayor que cero."""
    if value is None or Decimal(str(value)) <= 0:
        raise ValidationError("El precio debe ser mayor que cero.")
    return value


def validar_stock_minimo(value):
    """Valida que el umbral de reposición no sea negativo."""
    if value is None or value < 0:
        raise ValidationError("El stock mínimo no puede ser negativo.")
    return value
