import logging

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Producto

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Producto)
def alertar_stock_bajo(sender, instance, **kwargs):
    # Las vistas de movimientos pueden guardar una expresión F() en stock.
    if not isinstance(instance.stock, int):
        instance.refresh_from_db(fields=["stock", "stock_minimo"])
    if instance.stock <= instance.stock_minimo:
        logger.warning(
            "Stock bajo para %s: %s unidades (mínimo %s)",
            instance.nombre,
            instance.stock,
            instance.stock_minimo,
        )
