abas, acoes = map(int, input().split())

for _ in range(acoes):
    if input().strip() == 'fechou':
        abas += 1  # fecha uma aba, mas o malware abre outras duas
    else:
        abas -= 1  # clicar na propaganda encerra a aba

print(abas)
