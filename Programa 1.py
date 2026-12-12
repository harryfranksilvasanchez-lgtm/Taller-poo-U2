import math
from typing import Optional


def _validar_id_positivo(valor: int, nombre_campo: str = "id") -> int:
    if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
        raise ValueError(f"El campo '{nombre_campo}' debe ser un entero positivo.")
    return valor


def _validar_texto_obligatorio(valor: str, nombre_campo: str) -> str:
    if not isinstance(valor, str):
        raise ValueError(f"El campo '{nombre_campo}' debe ser una cadena de texto.")
    limpio = valor.strip()
    if not limpio:
        raise ValueError(f"El campo '{nombre_campo}' no puede estar vacío.")
    return limpio


class Estudiante:
    def __init__(self, id: int, nombre: str, correo: str) -> None:
        self._id = _validar_id_positivo(id, "id")
        self._nombre = _validar_texto_obligatorio(nombre, "nombre")
        self._correo = _validar_texto_obligatorio(correo, "correo")

    @property
    def id(self) -> int:
        return self._id

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def correo(self) -> str:
        return self._correo

    def renombrar(self, nuevo_nombre: str) -> None:
        nombre_validado = _validar_texto_obligatorio(nuevo_nombre, "nuevo_nombre")
        self._nombre = nombre_validado

    def __repr__(self) -> str:
        return f"Estudiante(id={self._id}, nombre='{self._nombre}', correo='{self._correo}')"


class Curso:
    def __init__(self, id: int, nombre: str, creditos: int) -> None:
        self._id = _validar_id_positivo(id, "id")
        self._nombre = _validar_texto_obligatorio(nombre, "nombre")
        self._creditos = _validar_id_positivo(creditos, "creditos")

    @property
    def id(self) -> int:
        return self._id

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def creditos(self) -> int:
        return self._creditos

    def __repr__(self) -> str:
        return f"Curso(id={self._id}, nombre='{self._nombre}', creditos={self._creditos})"


class Inscripcion:
    NOTA_PENDIENTE = None

    def __init__(self, estudiante: Estudiante, oferta: "Oferta") -> None:
        if not isinstance(estudiante, Estudiante):
            raise TypeError("Se requiere una instancia válida de Estudiante.")
        if not isinstance(oferta, Oferta):
            raise TypeError("Se requiere una instancia válida de Oferta.")
        self._estudiante = estudiante
        self._oferta = oferta
        self._nota: Optional[float] = self.NOTA_PENDIENTE

    @property
    def estudiante(self) -> Estudiante:
        return self._estudiante

    @property
    def oferta(self) -> "Oferta":
        return self._oferta

    @property
    def nota(self) -> Optional[float]:
        return self._nota

    def registrar_nota(self, valor: float) -> None:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("La nota debe ser un valor numérico.")
        nota_float = float(valor)
        if not math.isfinite(nota_float) or not (0.0 <= nota_float <= 20.0):
            raise ValueError("La nota debe ser un número finito entre 0 y 20.")
        self._nota = nota_float

    def __repr__(self) -> str:
        estado_nota = "PENDIENTE" if self._nota is None else f"{self._nota:.2f}"
        return f"Inscripcion(estudiante='{self._estudiante.nombre}', oferta={self._oferta.id}, nota={estado_nota})"


class Oferta:
    def __init__(self, id: int, curso: Curso, periodo: str, paralelo: str, cupo: int) -> None:
        self._id = _validar_id_positivo(id, "id")
        if not isinstance(curso, Curso):
            raise TypeError("La oferta debe asociarse a un objeto Curso válido.")
        self._curso = curso
        self._periodo = _validar_texto_obligatorio(periodo, "periodo")
        self._paralelo = _validar_texto_obligatorio(paralelo, "paralelo")
        self._cupo = _validar_id_positivo(cupo, "cupo")
        self._inscripciones: list[Inscripcion] = []

    @property
    def id(self) -> int:
        return self._id

    @property
    def curso(self) -> Curso:
        return self._curso

    @property
    def periodo(self) -> str:
        return self._periodo

    @property
    def paralelo(self) -> str:
        return self._paralelo

    @property
    def cupo(self) -> int:
        return self._cupo

    @property
    def inscripciones(self) -> tuple[Inscripcion, ...]:
        return tuple(self._inscripciones)

    def buscar_inscripcion(self, estudiante: Estudiante) -> Optional[Inscripcion]:
        for ins in self._inscripciones:
            if ins.estudiante.id == estudiante.id:
                return ins
        return None

    def inscribir(self, estudiante: Estudiante) -> Inscripcion:
        if not isinstance(estudiante, Estudiante):
            raise TypeError("Debe proporcionar un objeto Estudiante válido.")
        if self.buscar_inscripcion(estudiante) is not None:
            raise ValueError(f"El estudiante '{estudiante.nombre}' (ID {estudiante.id}) ya está inscrito en esta oferta.")
        if len(self._inscripciones) >= self._cupo:
            raise ValueError(f"No hay cupo disponible en la oferta {self._id} (máximo {self._cupo}).")

        nueva_inscripcion = Inscripcion(estudiante, self)
        self._inscripciones.append(nueva_inscripcion)
        return nueva_inscripcion

    def __repr__(self) -> str:
        return (
            f"Oferta(id={self._id}, curso='{self._curso.nombre}', periodo='{self._periodo}', "
            f"paralelo='{self._paralelo}', inscritos={len(self._inscripciones)}/{self._cupo})"
        )


class GrupoEstudio:
    def __init__(self, nombre: str) -> None:
        self._nombre = _validar_texto_obligatorio(nombre, "nombre")
        self._estudiantes: list[Estudiante] = []

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def estudiantes(self) -> tuple[Estudiante, ...]:
        return tuple(self._estudiantes)

    def agregar_estudiante(self, estudiante: Estudiante) -> None:
        if not isinstance(estudiante, Estudiante):
            raise TypeError("Solo se pueden agregar instancias de Estudiante.")
        if any(e.id == estudiante.id for e in self._estudiantes):
            raise ValueError("El estudiante ya pertenece a este grupo de estudio.")
        self._estudiantes.append(estudiante)

    def retirar_estudiante(self, estudiante: Estudiante) -> None:
        if not isinstance(estudiante, Estudiante):
            raise TypeError("Se requiere una instancia de Estudiante.")
        self._estudiantes = [e for e in self._estudiantes if e.id != estudiante.id]


class LineaInforme:
    def __init__(self, detalle: str, calificacion: float) -> None:
        self._detalle = _validar_texto_obligatorio(detalle, "detalle")
        if isinstance(calificacion, bool) or not isinstance(calificacion, (int, float)):
            raise TypeError("La calificación debe ser numérica.")
        cal_float = float(calificacion)
        if not math.isfinite(cal_float) or not (0.0 <= cal_float <= 20.0):
            raise ValueError("La calificación debe ser un número finito entre 0 y 20.")
        self._calificacion = cal_float

    @property
    def detalle(self) -> str:
        return self._detalle

    @property
    def calificacion(self) -> float:
        return self._calificacion

    def __repr__(self) -> str:
        return f"LineaInforme(detalle='{self._detalle}', calificacion={self._calificacion})"


class InformeAcademico:
    def __init__(self, id: int, fecha: str) -> None:
        self._id = _validar_id_positivo(id, "id")
        self._fecha = _validar_texto_obligatorio(fecha, "fecha")
        self._lineas: list[LineaInforme] = []

    @property
    def id(self) -> int:
        return self._id

    @property
    def fecha(self) -> str:
        return self._fecha

    @property
    def lineas(self) -> tuple[LineaInforme, ...]:
        return tuple(self._lineas)

    def agregar_linea(self, detalle: str, calificacion: float) -> None:
        nueva_linea = LineaInforme(detalle, calificacion)
        self._lineas.append(nueva_linea)


def registrar_prueba(
    num: int,
    nombre: str,
    entrada: str,
    estado_previo: str,
    resultado: str,
    estado_posterior: str,
    regla: str,
) -> None:
    print(f"[PRUEBA {num:02d}] {nombre}")
    print(f"  - Entrada:          {entrada}")
    print(f"  - Estado previo:    {estado_previo}")
    print(f"  - Resultado:        {resultado}")
    print(f"  - Estado posterior: {estado_posterior}")
    print(f"  - Regla protegida:  {regla}\n")


def ejecutar_pruebas() -> None:
    print("=== EJECUCIÓN DE MATRIZ MÍNIMA DE PRUEBAS ===\n")

    # 1. Constructor con id 0
    try:
        Estudiante(0, "Test", "test@example.com")
        assert False, "Debió fallar con id 0"
    except ValueError as e:
        registrar_prueba(
            1,
            "Constructor con id 0",
            "Estudiante(0, 'Test', 'test@example.com')",
            "Objeto inexistente",
            f"Rechazado con ValueError: {e}",
            "Ningún objeto creado",
            "Identificador positivo obligatorio (> 0)",
        )

    # 2. Nombre vacío o referencia None
    try:
        Estudiante(99, "   ", "vacio@example.com")
        assert False, "Debió fallar con nombre vacío"
    except ValueError as e:
        res_vacio = str(e)

    try:
        Oferta(100, None, "2026A", "P01", 2)  # type: ignore
        assert False, "Debió fallar con referencia None"
    except TypeError as e:
        res_none = str(e)

    registrar_prueba(
        2,
        "Nombre vacío o referencia None",
        "nombre='   ' / curso=None",
        "Objetos inexistentes",
        f"Rechazo claro -> ValueError: '{res_vacio}' | TypeError: '{res_none}'",
        "Ningún objeto inválido creado",
        "Obligatoriedad de texto no vacío y referencias de dominio válidas",
    )

    # Creación de objetos iniciales del caso
    ana = Estudiante(1, "Ana", "ana@example.com")
    luis = Estudiante(2, "Luis", "luis@example.com")
    sara = Estudiante(3, "Sara", "sara@example.com")
    curso_bd = Curso(10, "Base de Datos", 4)
    oferta_100 = Oferta(100, curso_bd, "2026A", "P01", 2)

    # 3. Inscribir Ana y Luis en oferta 100
    previo_3 = f"inscritos={len(oferta_100.inscripciones)}/{oferta_100.cupo}"
    ins_ana = oferta_100.inscribir(ana)
    ins_luis = oferta_100.inscribir(luis)
    assert len(oferta_100.inscripciones) == 2
    registrar_prueba(
        3,
        "Inscribir Ana y Luis en oferta 100",
        "oferta_100.inscribir(ana), oferta_100.inscribir(luis)",
        previo_3,
        "Inscripciones exitosas",
        f"inscritos={len(oferta_100.inscripciones)}/{oferta_100.cupo}",
        "Registro válido de inscripciones dentro del cupo",
    )

    # 4. Repetir inscripción de Ana
    previo_4 = f"inscritos={len(oferta_100.inscripciones)} ([Ana, Luis])"
    try:
        oferta_100.inscribir(ana)
        assert False, "Debió rechazar inscripción duplicada"
    except ValueError as e:
        assert len(oferta_100.inscripciones) == 2
        registrar_prueba(
            4,
            "Repetir inscripción de Ana",
            "oferta_100.inscribir(ana)",
            previo_4,
            f"Rechazado con ValueError: {e}",
            f"inscritos={len(oferta_100.inscripciones)} (se mantiene en 2)",
            "Unicidad de estudiante por oferta",
        )

    # 5. Inscribir a Sara con cupo lleno
    previo_5 = f"inscritos={len(oferta_100.inscripciones)}/{oferta_100.cupo}"
    try:
        oferta_100.inscribir(sara)
        assert False, "Debió rechazar por cupo lleno"
    except ValueError as e:
        assert len(oferta_100.inscripciones) == 2
        registrar_prueba(
            5,
            "Inscribir a Sara con cupo lleno",
            "oferta_100.inscribir(sara)",
            previo_5,
            f"Rechazado con ValueError: {e}",
            f"inscritos={len(oferta_100.inscripciones)}/{oferta_100.cupo}",
            "Control de límite máximo de cupo en la oferta",
        )

    # 6. Nota 18 y luego intento de nota 25
    ins_ana.registrar_nota(18)
    assert ins_ana.nota == 18.0
    previo_6 = f"nota={ins_ana.nota}"
    try:
        ins_ana.registrar_nota(25)
        assert False, "Debió rechazar nota 25"
    except ValueError as e:
        assert ins_ana.nota == 18.0
        registrar_prueba(
            6,
            "Nota 18 y luego intento de nota 25",
            "registrar_nota(18) -> registrar_nota(25)",
            previo_6,
            f"Rechazado con ValueError: {e}",
            f"nota={ins_ana.nota} (se conserva 18.0)",
            "Invariante de rango finito [0, 20] y conservación de estado previo",
        )

    # 7. Nombre válido y luego intento vacío
    ana.renombrar("  Ana María  ")
    assert ana.nombre == "Ana María"
    previo_7 = f"nombre='{ana.nombre}'"
    try:
        ana.renombrar("   ")
        assert False, "Debió rechazar nombre vacío"
    except ValueError as e:
        assert ana.nombre == "Ana María"
        registrar_prueba(
            7,
            "Nombre válido y luego intento vacío",
            "renombrar('  Ana María  ') -> renombrar('   ')",
            previo_7,
            f"Rechazado con ValueError: {e}",
            f"nombre='{ana.nombre}' (sin espacios externos, conserva valor válido)",
            "Normalización (strip) y validación previa a la mutación",
        )

    # 8. Modificar colección obtenida
    previo_8 = f"tipo={type(oferta_100.inscripciones).__name__}, len={len(oferta_100.inscripciones)}"
    coleccion_externa = oferta_100.inscripciones
    try:
        coleccion_externa.append(Inscripcion(sara, oferta_100))  # type: ignore
        assert False, "Una tupla no debe tener append"
    except AttributeError as e:
        assert len(oferta_100.inscripciones) == 2
        registrar_prueba(
            8,
            "Modificar colección obtenida",
            "oferta_100.inscripciones.append(...)",
            previo_8,
            f"Bloqueado con AttributeError: {e}",
            f"len={len(oferta_100.inscripciones)} (colección interna intacta)",
            "Encapsulamiento de colección interna mediante vista inmutable (tuple)",
        )

    # 9. Retirar estudiante del grupo
    grupo = GrupoEstudio("Ciberseguridad y POO")
    grupo.agregar_estudiante(ana)
    previo_9 = f"grupo.estudiantes={len(grupo.estudiantes)}, ana={ana}"
    grupo.retirar_estudiante(ana)
    assert len(grupo.estudiantes) == 0
    assert ana.id == 1 and ana.nombre == "Ana María"
    registrar_prueba(
        9,
        "Retirar estudiante del grupo",
        "grupo.retirar_estudiante(ana)",
        previo_9,
        "Estudiante retirado del grupo correctamente",
        f"grupo.estudiantes={len(grupo.estudiantes)}, ana sigue existiendo: {ana}",
        "Agregación compartida: ciclo de vida independiente del objeto Estudiante",
    )

    # 10. Líneas de dos informes
    inf_1 = InformeAcademico(1, "2026-10-01")
    inf_2 = InformeAcademico(2, "2026-10-02")
    inf_1.agregar_linea("Parcial 1", 19.0)
    inf_1.agregar_linea("Taller POO", 20.0)
    inf_2.agregar_linea("Parcial 1", 15.0)
    assert len(inf_1.lineas) == 2 and len(inf_2.lineas) == 1
    assert inf_1.lineas[0] is not inf_2.lineas[0]
    registrar_prueba(
        10,
        "Líneas de dos informes",
        "inf_1.agregar_linea(...) e inf_2.agregar_linea(...)",
        "Dos informes vacíos independientes",
        "Cada informe crea y administra sus propias instancias de LineaInforme",
        f"inf_1 tiene {len(inf_1.lineas)} líneas; inf_2 tiene {len(inf_2.lineas)} línea (sin compartir referencias)",
        "Composición UML: propiedad exclusiva y creación interna de partes",
    )

    print("=== TODAS LAS ASERCIONES SUPERADAS EXITOSAMENTE ===")


if __name__ == "__main__":
    ejecutar_pruebas()
