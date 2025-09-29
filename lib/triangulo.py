get_identificador() -> str:
	return "triángulo"

get_area(base: float, altura: float) -> float:
	area = base*(altura/2)
	return area

get_perimetro(lado_a: float, lado_b: float, lado_c: float) -> float:
	perimetro = lado_a + lado_b + lado_c
	return perimetro
