import math
from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Figura:
    nome: str
    campos: tuple[str, ...]
    calcular: Callable[[dict[str, float]], float]


def _triangulo_valido(a: float, b: float, c: float) -> bool:
    return a + b > c and a + c > b and b + c > a


def _area_triangulo(medidas: dict[str, float]) -> float:
    a, b, c = medidas["Lado A"], medidas["Lado B"], medidas["Lado C"]
    if not _triangulo_valido(a, b, c):
        raise ValueError("A soma de dois lados precisa ser maior que o terceiro.")
    semiperimetro = (a + b + c) / 2
    return math.sqrt(
        semiperimetro
        * (semiperimetro - a)
        * (semiperimetro - b)
        * (semiperimetro - c)
    )


def _area_trapezio(medidas: dict[str, float]) -> float:
    base_maior, base_menor = medidas["Base maior"], medidas["Base menor"]
    if base_maior <= base_menor:
        raise ValueError("A base maior precisa ser maior que a base menor.")
    return (base_maior + base_menor) * medidas["Altura"] / 2


def _area_losango(medidas: dict[str, float]) -> float:
    return medidas["Diagonal maior"] * medidas["Diagonal menor"] / 2


def _volume_piramide(medidas: dict[str, float]) -> float:
    return medidas["Lado da base"] ** 2 * medidas["Altura"] / 3


FIGURAS: dict[str, list[Figura]] = {
    "Perímetro": [
        Figura("Quadrado", ("Lado",), lambda m: 4 * m["Lado"]),
        Figura("Retângulo", ("Base", "Altura"), lambda m: 2 * (m["Base"] + m["Altura"])),
        Figura("Círculo", ("Raio",), lambda m: 2 * math.pi * m["Raio"]),
        Figura(
            "Triângulo",
            ("Lado A", "Lado B", "Lado C"),
            lambda m: m["Lado A"] + m["Lado B"] + m["Lado C"],
        ),
        Figura("Paralelogramo", ("Base", "Lado"), lambda m: 2 * (m["Base"] + m["Lado"])),
        Figura(
            "Trapézio",
            ("Base maior", "Base menor", "Lado A", "Lado B"),
            lambda m: m["Base maior"] + m["Base menor"] + m["Lado A"] + m["Lado B"],
        ),
        Figura("Losango", ("Lado",), lambda m: 4 * m["Lado"]),
    ],
    "Área": [
        Figura("Quadrado", ("Lado",), lambda m: m["Lado"] ** 2),
        Figura("Retângulo", ("Base", "Altura"), lambda m: m["Base"] * m["Altura"]),
        Figura("Círculo", ("Raio",), lambda m: math.pi * m["Raio"] ** 2),
        Figura("Triângulo", ("Lado A", "Lado B", "Lado C"), _area_triangulo),
        Figura("Paralelogramo", ("Base", "Altura"), lambda m: m["Base"] * m["Altura"]),
        Figura("Trapézio", ("Base maior", "Base menor", "Altura"), _area_trapezio),
        Figura("Losango", ("Diagonal maior", "Diagonal menor"), _area_losango),
    ],
    "Volume": [
        Figura("Cubo", ("Aresta",), lambda m: m["Aresta"] ** 3),
        Figura(
            "Paralelepípedo",
            ("Comprimento", "Largura", "Altura"),
            lambda m: m["Comprimento"] * m["Largura"] * m["Altura"],
        ),
        Figura("Esfera", ("Raio",), lambda m: 4 * math.pi * m["Raio"] ** 3 / 3),
        Figura("Cilindro", ("Raio", "Altura"), lambda m: math.pi * m["Raio"] ** 2 * m["Altura"]),
        Figura("Cone", ("Raio", "Altura"), lambda m: math.pi * m["Raio"] ** 2 * m["Altura"] / 3),
        Figura("Pirâmide de base quadrada", ("Lado da base", "Altura"), _volume_piramide),
    ],
}


def interpretar_medida(texto: str) -> float:
    texto = texto.strip().replace(" ", "")
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        medida = float(texto)
    except ValueError as erro:
        raise ValueError("Digite um número válido, como 2,5.") from erro
    if not math.isfinite(medida) or medida <= 0:
        raise ValueError("As medidas precisam ser números maiores que zero.")
    return medida


def formatar_numero(valor: float) -> str:
    formatado = f"{valor:,.4f}".rstrip("0").rstrip(".")
    return formatado.replace(",", "X").replace(".", ",").replace("X", ".")
