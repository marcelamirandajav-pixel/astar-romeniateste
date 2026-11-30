print()
print('Cidades com apenas uma estrada (pontas no mapa):')
for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print(f'  {cidade}')
print()
print('Cidades com heurística menor que 200 km:')
for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(f'  {cidade}: {heuristica_bucareste[cidade]} km')
print("Estrada mais longa do mapa:")
max_custo = 0
estrada_mais_longa = ("", "", 0)  # (cidade1, cidade2, custo)
for cidade in mapa_romenia:
    for vizinho, custo in mapa_romenia[cidade]:
        if custo > max_custo:
            max_custo = custo
            estrada_mais_longa = (cidade, vizinho, custo)
print(f'  {estrada_mais_longa[0]} -> {estrada_mais_longa[1]} = {estrada_mais_longa[2]} km')

      
