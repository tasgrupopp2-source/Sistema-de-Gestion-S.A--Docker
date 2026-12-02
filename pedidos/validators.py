import re

from django.core.exceptions import ValidationError

CUIT_RE = re.compile(r"^\d{2}-\d{8}-\d$")

# Se usan los valores persistidos para evitar una importación circular con models.py.
TRANSICIONES = {
    "pendiente": {"preparado": ("deposito",)},
    "preparado": {"controlado": ("deposito",)},
    "controlado": {"facturado": ("administracion",)},
    "facturado": {"entregado": ("deposito",)},
}


def validar_cuit(value):
    if not CUIT_RE.fullmatch(str(value or "")):
        raise ValidationError("El CUIT debe tener el formato XX-XXXXXXXX-X.")
    return value


def _roles_usuario(usuario):
    roles = set()
    if usuario is None or not getattr(usuario, "is_authenticated", False):
        return roles
    if getattr(usuario, "is_superuser", False) or getattr(usuario, "is_staff", False):
        roles.add("administracion")
    for attr in ("role", "rol"):
        value = getattr(usuario, attr, None)
        if value:
            roles.add(value)
    return roles


def validar_cambio_estado(pedido, nuevo_estado, usuario):
    if nuevo_estado == pedido.estado:
        return False, "El pedido ya se encuentra en ese estado."
    roles_permitidos = TRANSICIONES.get(pedido.estado, {}).get(nuevo_estado)
    if roles_permitidos is None:
        return False, "El pedido solo puede avanzar al siguiente estado permitido."
    if not _roles_usuario(usuario).intersection(roles_permitidos):
        return False, "No tenés permiso para realizar esta transición."
    return True, ""


def validar_stock_disponible(pedido):
    return [
        detalle.producto
        for detalle in pedido.detalles.select_related("producto")
        if detalle.producto.stock < detalle.cantidad
    ]
