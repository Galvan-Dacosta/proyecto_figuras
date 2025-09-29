def get_identificador():
    return 'rectángulo'

def get_area(lado_1: float, lado_2: float) -> float:
    area = lado_1*lado_2
    return area

def get_perimetro(lado_1: float, lado_2: float) -> float:
    perimetro = lado_1*2 + lado_2*2
    return perimetro