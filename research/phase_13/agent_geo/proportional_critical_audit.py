exec(open('proportional_critical.py',encoding='utf8').read().split('prod=')[0])
prod=R([-108])/(L*s)
dif=(3*L*s*s+2*M*s+N)/L
print('product',prod.fact())
print('difference product',dif.fact())
print('ratio', (dif/prod).fact())
