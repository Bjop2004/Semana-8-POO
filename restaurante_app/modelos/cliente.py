from dataclasses import dataclass

@dataclass
class Cliente:
    id_cliente: int
    nombre: str
    correo: str

    # Método común para evidenciar polimorfismo
    def mostrar_informacion(self):
        return f"Cliente {self.id_cliente}: {self.nombre} ({self.correo})"
