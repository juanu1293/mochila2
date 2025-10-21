def ejecutar_combinacion_reduccion(productos, capacidad, parametros):
    """
    Heurística de reducción: Menor combinación lineal.
    Elimina productos con menor (k1*costo + k2*volumen) hasta cumplir la capacidad.
    Ejecuta varias veces con diferentes k1 y selecciona la mejor solución.
    """

    repeticiones = parametros.get("repeticiones", 1)
    factores = parametros.get("factores", [])
    resultados_iter = []

    for i in range(repeticiones):
        k1, k2 = factores[i]
        print(f"\n=== Iteración {i + 1}: k1={k1:.2f}, k2={k2:.2f} ===")

        # Copiar lista de productos
        seleccionados = productos[:]
        eliminados = []

        # Calcular volumen y costo total inicial
        volumen_total = sum(p['volumen'] for p in seleccionados)
        costo_total = sum(p['costo'] for p in seleccionados)

        # Mientras el volumen total supere la capacidad, eliminar el de menor combinación lineal
        while volumen_total > capacidad and seleccionados:
            producto_min = min(
                seleccionados, key=lambda p: k1 * p['costo'] + k2 * p['volumen']
            )
            seleccionados.remove(producto_min)
            eliminados.append(producto_min['nombre'])
            volumen_total -= producto_min['volumen']
            costo_total -= producto_min['costo']

        # Crear vector solución
        nombres_sel = {p['nombre'] for p in seleccionados}
        vector_solucion = [1 if p['nombre'] in nombres_sel else 0 for p in productos]

        # === Mostrar resultados de esta iteración ===
        print("Orden de eliminación:")
        for idx, nombre in enumerate(eliminados, 1):
            print(f"{idx}. {nombre}")

        print("\nProductos finales seleccionados:")
        print(f"{'Producto':<15}{'Costo':<10}{'Volumen':<10}")
        print("-" * 40)
        for p in seleccionados:
            print(f"{p['nombre']:<15}{p['costo']:<10}{p['volumen']:<10}")
        print("-" * 40)
        print(f"Volumen total ocupado: {volumen_total}")
        print(f"Costo total: {costo_total}")
        print(f"Vector solución: {vector_solucion}")

        # === Guardar resultados en archivo ===
        with open("resultados.txt", "a", encoding="utf-8") as f:
            f.write(f"=== RESULTADOS: Heurística Menor Combinación Lineal (Iteración {i+1}) ===\n")
            f.write(f"k1={k1:.2f}, k2={k2:.2f}\n")
            if eliminados:
                f.write("Orden de eliminación:\n")
                for j, nombre in enumerate(eliminados, 1):
                    f.write(f"{j}. {nombre}\n")
            else:
                f.write("No se eliminaron productos (ya estaba dentro de la capacidad).\n")

            f.write("\nProductos finales seleccionados:\n")
            f.write(f"{'Producto':<15}{'Costo':<10}{'Volumen':<10}\n")
            f.write("-" * 40 + "\n")
            for p in seleccionados:
                f.write(f"{p['nombre']:<15}{p['costo']:<10}{p['volumen']:<10}\n")
            f.write("-" * 40 + "\n")
            f.write(f"Volumen total ocupado: {volumen_total}\n")
            f.write(f"Costo total: {costo_total}\n")
            f.write(f"Vector solución: {vector_solucion}\n\n")

        resultados_iter.append({
            'seleccionados': seleccionados,
            'volumen_total': volumen_total,
            'costo_total': costo_total,
            'vector': vector_solucion,
            'k1': k1,
            'k2': k2
        })

    # === Seleccionar mejor resultado (mayor costo_total) ===
    if not resultados_iter:
        return None

    mejor = max(resultados_iter, key=lambda x: x['costo_total'])

    return {
        'seleccionados': mejor['seleccionados'],
        'volumen_total': mejor['volumen_total'],
        'costo_total': mejor['costo_total'],
        'vector': mejor['vector']
    }
