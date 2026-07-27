from pydantic import BaseModel, Field

class RespuestaSoporte(BaseModel):
    """Esquema de datos para la salida del modelo generador."""
    categoria: str = Field(description="Categoría de la consulta (ej. 'soporte_tecnico', 'ventas')")
    respuesta_cliente: str = Field(description="Respuesta amigable y profesional dirigida al usuario")
    acciones_sugeridas: list[str] = Field(description="Lista de acciones o pasos sugeridos")