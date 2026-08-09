cursos = [{"nombre": "HTML: Sin Fronteras", "estado": "en progreso"},
          {"nombre": "CSS3: Sin Fronteras", "estado": "completado"},
          {"nombre": "SQL: Sin Fronteras", "estado": "no iniciado"},
          {"nombre": "Python: HTML, CSS, Flask, MySQL", "estado": "en progreso"},
          {"nombre": "Aprende Javascript, HTML5, CSS3 y NodeJS desde cero",
              "estado": "completado"},
          {"nombre": "React - Guía definitiva: hooks, router, redux, next + Proyectos",
              "estado": "no iniciado"},
          {"nombre": "TypeScript: sin fronteras", "estado": "completado"},
          {"nombre": "Ultimate Python", "estado": "en progreso"},
          {"nombre": "Ultimate Linux", "estado": "completado"},
          {"nombre": "Ultimate Docker", "estado": "no iniciado"},
          {"nombre": "Ultimate GIT + GITHUB", "estado": "en progreso"},
          {"nombre": "Ultimate JavaScript", "estado": "completado"},
          {"nombre": "Ultimate React", "estado": "no iniciado"},
          {"nombre": "Ultimate Java", "estado": "en progreso"}]


def mostrar_cursos(lista, titulo):
    print(f"{titulo}:")
    for i in lista:
        print(f"- {i}")


def estado_cursos(lista):
    cursos_no_iniciados = []
    cursos_en_progreso = []
    cursos_completados = []
    for elemento in lista:
        if elemento["estado"] == "no iniciado":
            cursos_no_iniciados.append(elemento["nombre"])
        elif elemento["estado"] == "en progreso":
            cursos_en_progreso.append(elemento["nombre"])
        else:
            cursos_completados.append(elemento["nombre"])
    mostrar_cursos(cursos_en_progreso, "Cursos en Progreso")
    mostrar_cursos(cursos_completados, "Cursos Completados")
    mostrar_cursos(cursos_no_iniciados, "Cursos No Iniciados")


estado_cursos(cursos)

"""   print("Cursos en Progreso:")
   for i in cursos_en_progreso:
        print(f"- {i}")
    print("Cursos Completados:")
    for i in cursos_completados:
        print(f"- {i}")
    print("Cursos No Iniciados")
    for i in cursos_no_iniciados:
        print(f"- {i}")
 """
