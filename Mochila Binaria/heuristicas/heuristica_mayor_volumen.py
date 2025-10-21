def ejecutar_vol(productos, capacidad):
    """
    Heurística de reducción: Mayor Volumen.
    Comienza con todos los productos seleccionados y elimina los de mayor volumen
    hasta que el volumen total esté dentro o igual a la capacidad de la mochila.
    """

    # Copiar productos iniciales
    seleccionados = productos[:]
    eliminados = []

    # Calcular volumen y costo total inicial
    volumen_total = sum(p['volumen'] for p in seleccionados)
    costo_total = sum(p['costo'] for p in seleccionados)

    # Mientras el volumen total supere la capacidad, eliminar el de mayor volumen
    while volumen_total > capacidad and seleccionados:
        producto_max = max(seleccionados, key=lambda x: x['volumen'])
        seleccionados.remove(producto_max)
        eliminados.append(producto_max['nombre'])
        volumen_total -= producto_max['volumen']
        costo_total -= producto_max['costo']

    # Crear vector solución (1 si quedó seleccionado, 0 si fue eliminado)
    nombres_sel = {p['nombre'] for p in seleccionados}
    vector_solucion = [1 if p['nombre'] in nombres_sel else 0 for p in productos]

    # === Mostrar resultados en consola ===
    print("\n=== RESULTADOS: Heurística Mayor Volumen ===")
    if eliminados:
        print("Orden de eliminación:")
        for i, nombre in enumerate(eliminados, 1):
            print(f"{i}. {nombre}")
    else:
        print("No se eliminaron productos (ya estaba dentro de la capacidad).")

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
        f.write("=== RESULTADOS: Heurística Mayor Volumen ===\n")
        if eliminados:
            f.write("Orden de eliminación:\n")
            for i, nombre in enumerate(eliminados, 1):
                f.write(f"{i}. {nombre}\n")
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

    # === Retornar resultado estándar (para comparación en el main) ===
    return {
        'seleccionados': seleccionados,
        'volumen_total': volumen_total,
        'costo_total': costo_total,
        'vector': vector_solucion
    }
