"""Core modules do Motor Emocional.

Os submódulos leves (`emotional_matrix`, `virtual_liver`) são importados
diretamente — só precisam de numpy, dependência base do núcleo. Os
submódulos pesados são carregados sob demanda (lazy import, PEP 562):
`import core` sozinho não exige ChromaDB, matplotlib nem FastAPI. O acesso
a um nome público importa o submódulo correspondente — e só nesse momento
a falta da dependência vira erro, com mensagem clara no próprio submódulo.
"""
from __future__ import annotations

import importlib

from .emotional_matrix import EmotionalMatrix
from .virtual_liver import VirtualLiver

__all__ = [
    "EmotionalMatrix",
    "VirtualLiver",
    "TriangulationMemory",
    "PolicyEngine20",
    "CortexPreFrontal",
    "init_cortex",
    "get_cortex",
    "EmotionalDashboard",
    "init_dashboard",
    "get_dashboard",
    "MotorEmocional",
    "init_motor_emocional",
    "get_motor_emocional",
    "init_web_dashboard",
]

# Nome público -> submódulo que o define (importado sob demanda).
_LAZY_EXPORTS = {
    "TriangulationMemory": ".triangulation_memory",
    "PolicyEngine20": ".policy_engine",
    "CortexPreFrontal": ".cortex_prefrontal",
    "init_cortex": ".cortex_prefrontal",
    "get_cortex": ".cortex_prefrontal",
    "EmotionalDashboard": ".dashboard",
    "init_dashboard": ".dashboard",
    "get_dashboard": ".dashboard",
    "MotorEmocional": ".motor_sistema",
    "init_motor_emocional": ".motor_sistema",
    "get_motor_emocional": ".motor_sistema",
    "init_web_dashboard": ".web_server",
}


def __getattr__(name):
    module_name = _LAZY_EXPORTS.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module = importlib.import_module(module_name, __package__)
    value = getattr(module, name)
    globals()[name] = value
    return value


def __dir__():
    return sorted(set(__all__) | set(globals()))
