import sympy as sp
from sympy import symbols, limit, sin, exp, sqrt, oo, Abs

# Definindo símbolos
x = symbols('x')

print("=" * 80)
print("QUESTÃO 1 - LIMITES")
print("=" * 80)

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(a) Substituição simples por fatoração")
print("Contexto: Regularização L2 em funções de custo")
print("Problema: lim(x→2) (x² - 4)/(x - 2)")
print("-" * 50)

def limite_a():
    resultado = limit((x**2 - 4)/(x - 2), x, 2)
    print(f"Passo 1: Fatorar x² - 4 = (x-2)(x+2)")
    print(f"Passo 2: Simplificar: (x-2)(x+2)/(x-2) = x+2")
    print(f"Passo 3: Calcular limite: lim(x→2) (x+2) = {resultado}")
    return resultado

resposta_a = limite_a()
print(f"RESPOSTA (a): {resposta_a}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(b) Substituição simples por racionalização")
print("Contexto: Normalização de features em pré-processamento")
print("Problema: lim(x→0) (√(x+1) - 1)/x")
print("-" * 50)

def limite_b():
    resultado = limit((sqrt(x+1) - 1)/x, x, 0)
    print(f"Passo 1: Racionalizar multiplicando por (√(x+1)+1)/(√(x+1)+1)")
    print(f"Passo 2: Simplificar numerador: (x+1-1) = x")
    print(f"Passo 3: Simplificar denominador: x(√(x+1)+1)")
    print(f"Passo 4: Cancelar x: 1/(√(x+1)+1)")
    print(f"Passo 5: Calcular limite: {resultado}")
    return resultado

resposta_b = limite_b()
print(f"RESPOSTA (b): {resposta_b}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(c) Substituição simples por trigonométrica")
print("Contexto: Redes neurais para processamento de sinais")
print("Problema: lim(x→0) sin(3x)/x")
print("-" * 50)

def limite_c():
    resultado = limit(sin(3*x)/x, x, 0)
    print(f"Passo 1: Usar limite fundamental: lim(x→0) sin(kx)/x = k")
    print(f"Passo 2: k = 3, portanto limite = 3")
    print(f"Passo 3: Calcular limite: {resultado}")
    return resultado

resposta_c = limite_c()
print(f"RESPOSTA (c): {resposta_c}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(d) Teorema L'Hôpital")
print("Contexto: Taxa de aprendizado adaptativo")
print("Problema: lim(x→0) (e^x - 1)/x")
print("-" * 50)

def limite_d():
    resultado = limit((exp(x) - 1)/x, x, 0)
    print(f"Passo 1: Verificar indeterminação 0/0")
    print(f"Passo 2: Aplicar L'Hôpital: derivar numerador e denominador")
    print(f"Passo 3: Derivada do numerador: d/dx(e^x - 1) = e^x")
    print(f"Passo 4: Derivada do denominador: d/dx(x) = 1")
    print(f"Passo 5: Calcular novo limite: lim(x→0) e^x/1 = 1")
    print(f"Passo 6: Calcular limite: {resultado}")
    return resultado

resposta_d = limite_d()
print(f"RESPOSTA (d): {resposta_d}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(e) Substituição simples com +∞")
print("Contexto: Comportamento de funções de ativação")
print("Problema: lim(x→+∞) (2x² + 3x)/(x² - 1)")
print("-" * 50)

def limite_e():
    resultado = limit((2*x**2 + 3*x)/(x**2 - 1), x, oo)
    print(f"Passo 1: Dividir numerador e denominador por x²")
    print(f"Passo 2: (2 + 3/x)/(1 - 1/x²)")
    print(f"Passo 3: Quando x→∞, 3/x→0 e 1/x²→0")
    print(f"Passo 4: Resultado: 2/1 = 2")
    print(f"Passo 5: Calcular limite: {resultado}")
    return resultado

resposta_e = limite_e()
print(f"RESPOSTA (e): {resposta_e}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(f) Substituição simples com -∞")
print("Contexto: Sensibilidade a outliers negativos")
print("Problema: lim(x→-∞) (x³ + 2x)/(x² - 5)")
print("-" * 50)

def limite_f():
    resultado = limit((x**3 + 2*x)/(x**2 - 5), x, -oo)
    print(f"Passo 1: Dividir numerador e denominador por x²")
    print(f"Passo 2: (x + 2/x)/(1 - 5/x²)")
    print(f"Passo 3: Quando x→-∞, 2/x→0 e 5/x²→0")
    print(f"Passo 4: Resultado: -∞/1 = -∞")
    print(f"Passo 5: Calcular limite: {resultado}")
    return resultado

resposta_f = limite_f()
print(f"RESPOSTA (f): {resposta_f}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(g) Limite pela esquerda")
print("Contexto: Continuidade da função ReLU")
print("Problema: lim(x→0⁻) |x|/x")
print("-" * 50)

def limite_g():
    resultado = limit(Abs(x)/x, x, 0, dir='-')
    print(f"Passo 1: Para x→0⁻, |x| = -x")
    print(f"Passo 2: Expressão: (-x)/x = -1")
    print(f"Passo 3: Calcular limite: {resultado}")
    return resultado

resposta_g = limite_g()
print(f"RESPOSTA (g): {resposta_g}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(h) Limite pela direita")
print("Contexto: Complemento da análise da ReLU")
print("Problema: lim(x→0⁺) |x|/x")
print("-" * 50)

def limite_h():
    resultado = limit(Abs(x)/x, x, 0, dir='+')
    print(f"Passo 1: Para x→0⁺, |x| = x")
    print(f"Passo 2: Expressão: x/x = 1")
    print(f"Passo 3: Calcular limite: {resultado}")
    return resultado

resposta_h = limite_h()
print(f"RESPOSTA (h): {resposta_h}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(i) Indeterminação 0/0")
print("Contexto: Otimização de hiperparâmetros")
print("Problema: lim(x→1) (x² - 1)/(x - 1)")
print("-" * 50)

def limite_i():
    resultado = limit((x**2 - 1)/(x - 1), x, 1)
    print(f"Passo 1: Fatorar x² - 1 = (x-1)(x+1)")
    print(f"Passo 2: Simplificar: (x-1)(x+1)/(x-1) = x+1")
    print(f"Passo 3: Calcular limite: lim(x→1) (x+1) = 2")
    print(f"Passo 4: Calcular limite: {resultado}")
    return resultado

resposta_i = limite_i()
print(f"RESPOSTA (i): {resposta_i}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(j) Indeterminação ∞/∞")
print("Contexto: Comparação de complexidade de modelos")
print("Problema: lim(x→∞) (3x³ + 2x)/(5x³ - x² + 7)")
print("-" * 50)

def limite_j():
    resultado = limit((3*x**3 + 2*x)/(5*x**3 - x**2 + 7), x, oo)
    print(f"Passo 1: Dividir numerador e denominador por x³")
    print(f"Passo 2: (3 + 2/x²)/(5 - 1/x + 7/x³)")
    print(f"Passo 3: Quando x→∞, termos com x no denominador → 0")
    print(f"Passo 4: Resultado: 3/5")
    print(f"Passo 5: Calcular limite: {resultado}")
    return resultado

resposta_j = limite_j()
print(f"RESPOSTA (j): {resposta_j}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(k) Indeterminação ∞·0")
print("Contexto: Técnicas de regularização")
print("Problema: lim(x→∞) x · (1/(x² + 1))")
print("-" * 50)

def limite_k():
    resultado = limit(x * (1/(x**2 + 1)), x, oo)
    print(f"Passo 1: Reescrever: x/(x² + 1)")
    print(f"Passo 2: Dividir numerador e denominador por x²")
    print(f"Passo 3: (1/x)/(1 + 1/x²)")
    print(f"Passo 4: Quando x→∞, 1/x→0 e 1/x²→0")
    print(f"Passo 5: Resultado: 0/1 = 0")
    print(f"Passo 6: Calcular limite: {resultado}")
    return resultado

resposta_k = limite_k()
print(f"RESPOSTA (k): {resposta_k}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(l) Indeterminação ∞−∞")
print("Contexto: Diferença entre funções de custo divergentes")
print("Problema: lim(x→∞) (√(x² + x) - x)")
print("-" * 50)

def limite_l():
    resultado = limit(sqrt(x**2 + x) - x, x, oo)
    print(f"Passo 1: Multiplicar e dividir pelo conjugado")
    print(f"Passo 2: [(√(x²+x)-x)(√(x²+x)+x)]/(√(x²+x)+x)")
    print(f"Passo 3: Simplificar numerador: (x²+x) - x² = x")
    print(f"Passo 4: Expressão: x/(√(x²+x)+x)")
    print(f"Passo 5: Dividir numerador e denominador por x")
    print(f"Passo 6: 1/(√(1+1/x)+1)")
    print(f"Passo 7: Quando x→∞, 1/x→0, resultado: 1/2")
    print(f"Passo 8: Calcular limite: {resultado}")
    return resultado

resposta_l = limite_l()
print(f"RESPOSTA (l): {resposta_l}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(m) Indeterminação 1^∞")
print("Contexto: Aprendizado por reforço")
print("Problema: lim(x→∞) (1 + 1/x)^x")
print("-" * 50)

def limite_m():
    resultado = limit((1 + 1/x)**x, x, oo)
    print(f"Passo 1: Este é o limite fundamental que define e")
    print(f"Passo 2: Resultado conhecido: e")
    print(f"Passo 3: Calcular limite: {resultado}")
    return resultado

resposta_m = limite_m()
print(f"RESPOSTA (m): {resposta_m}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(n) Indeterminação 0⁰")
print("Contexto: Inicialização de pesos em redes neurais")
print("Problema: lim(x→0⁺) x^x")
print("-" * 50)

def limite_n():
    resultado = limit(x**x, x, 0, dir='+')
    print(f"Passo 1: Seja y = x^x")
    print(f"Passo 2: ln y = x ln x")
    print(f"Passo 3: lim(x→0⁺) x ln x = 0 (por L'Hôpital)")
    print(f"Passo 4: Portanto lim(x→0⁺) ln y = 0")
    print(f"Passo 5: lim(x→0⁺) y = e⁰ = 1")
    print(f"Passo 6: Calcular limite: {resultado}")
    return resultado

resposta_n = limite_n()
print(f"RESPOSTA (n): {resposta_n}")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(o) Indeterminação ∞⁰")
print("Contexto: Comportamento assintótico em LLMs")
print("Problema: lim(x→∞) (1 + e^x)^(1/x)")
print("-" * 50)

def limite_o():
    resultado = limit((1 + exp(x))**(1/x), x, oo)
    print(f"Passo 1: Seja y = (1 + e^x)^(1/x)")
    print(f"Passo 2: ln y = ln(1 + e^x)/x")
    print(f"Passo 3: Aplicar L'Hôpital: derivar numerador e denominador")
    print(f"Passo 4: d/dx[ln(1+e^x)] = e^x/(1+e^x)")
    print(f"Passo 5: d/dx[x] = 1")
    print(f"Passo 6: lim(x→∞) [e^x/(1+e^x)]/1 = 1")
    print(f"Passo 7: Portanto lim(x→∞) ln y = 1")
    print(f"Passo 8: lim(x→∞) y = e¹ = e")
    print(f"Passo 9: Calcular limite: {resultado}")
    return resultado

resposta_o = limite_o()
print(f"RESPOSTA (o): {resposta_o}")

import sympy as sp
from sympy import symbols, diff, sin, cos, tan, exp, log, ln, sqrt, sec

# Definindo símbolos
x = symbols('x')

print("\n" + "=" * 60)
print("QUESTÃO 2 - DERIVADAS")
print("=" * 60)

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(a) Regra da potência")
print("Contexto: Funções de custo polinomiais")
print("Problema: f(x) = (2x + 1)³")
print("-" * 50)

def derivada_a():
    f = (2*x + 1)**3
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar regra da cadeia: d/dx[u³] = 3u²·du/dx")
    print(f"Passo 2: u = 2x + 1, du/dx = 2")
    print(f"Passo 3: f'(x) = 3(2x+1)²·2 = 6(2x+1)²")
    print(f"Passo 4: Calcular derivada: 6(2x+1)²")
    return derivada

resposta_2a = derivada_a()
print(f"RESPOSTA (a): 6(2x+1)²")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(b) Regra do produto")
print("Contexto: Cálculo do gradiente em camadas de redes neurais")
print("Problema: f(x) = x² · e^x")
print("-" * 50)

def derivada_b():
    f = x**2 * exp(x)
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar regra do produto: d/dx[uv] = u'v + uv'")
    print(f"Passo 2: u = x², u' = 2x")
    print(f"Passo 3: v = e^x, v' = e^x")
    print(f"Passo 4: f'(x) = 2x·e^x + x²·e^x = e^x(2x + x²)")
    print(f"Passo 5: Calcular derivada: e^x(2x + x²)")
    return derivada

resposta_2b = derivada_b()
print(f"RESPOSTA (b): e^x(2x + x²)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(c) Regra do quociente")
print("Contexto: Normalização em camadas de atenção")
print("Problema: f(x) = x/(1 + x²)")
print("-" * 50)

def derivada_c():
    f = x/(1 + x**2)
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar regra do quociente: d/dx[u/v] = (u'v - uv')/v²")
    print(f"Passo 2: u = x, u' = 1")
    print(f"Passo 3: v = 1 + x², v' = 2x")
    print(f"Passo 4: f'(x) = [1·(1+x²) - x·2x]/(1+x²)²")
    print(f"Passo 5: Simplificar: (1 + x² - 2x²)/(1+x²)² = (1 - x²)/(1+x²)²")
    print(f"Passo 6: Calcular derivada: (1 - x²)/(1+x²)²")
    return derivada

resposta_2c = derivada_c()
print(f"RESPOSTA (c): (1 - x²)/(1+x²)²")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(d) Derivada de função exponencial")
print("Contexto: Funções de ativação em LSTM")
print("Problema: f(x) = 2^x")
print("-" * 50)

def derivada_d():
    f = 2**x
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[a^x] = a^x · ln(a)")
    print(f"Passo 2: a = 2, ln(2) ≈ 0.693")
    print(f"Passo 3: f'(x) = 2^x · ln(2)")
    print(f"Passo 4: Calcular derivada: 2^x · ln(2)")
    return derivada

resposta_2d = derivada_d()
print(f"RESPOSTA (d): 2^x · ln(2)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(e) Derivada de e^u")
print("Contexto: Gradiente na função softmax")
print("Problema: f(x) = e^(2x)")
print("-" * 50)

def derivada_e():
    f = exp(2*x)
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[e^u] = e^u · du/dx")
    print(f"Passo 2: u = 2x, du/dx = 2")
    print(f"Passo 3: f'(x) = e^(2x) · 2 = 2e^(2x)")
    print(f"Passo 4: Calcular derivada: 2e^(2x)")
    return derivada

resposta_2e = derivada_e()
print(f"RESPOSTA (e): 2e^(2x)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(f) Derivada de logaritmo")
print("Contexto: Funções log-loss em classificação")
print("Problema: f(x) = log₂(x)")
print("-" * 50)

def derivada_f():
    f = log(x, 2)
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[logₐ(x)] = 1/(x·ln(a))")
    print(f"Passo 2: a = 2, ln(2) ≈ 0.693")
    print(f"Passo 3: f'(x) = 1/(x·ln(2))")
    print(f"Passo 4: Calcular derivada: 1/(x·ln(2))")
    return derivada

resposta_2f = derivada_f()
print(f"RESPOSTA (f): 1/(x·ln(2))")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(g) Derivada de ln u")
print("Contexto: Entropia cruzada em redes convolucionais")
print("Problema: f(x) = ln(3x)")
print("-" * 50)

def derivada_g():
    f = sp.ln(3*x)
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[ln(u)] = (1/u)·du/dx")
    print(f"Passo 2: u = 3x, du/dx = 3")
    print(f"Passo 3: f'(x) = (1/(3x))·3 = 1/x")
    print(f"Passo 4: Calcular derivada: 1/x")
    return derivada

resposta_2g = derivada_g()
print(f"RESPOSTA (g): 1/x")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(h) Derivada de u^v")
print("Contexto: Learning rate adaptativo")
print("Problema: f(x) = x^x")
print("-" * 50)

def derivada_h():
    f = x**x
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar diferenciação logarítmica")
    print(f"Passo 2: ln f(x) = x·ln x")
    print(f"Passo 3: Derivar implicitamente: f'(x)/f(x) = ln x + 1")
    print(f"Passo 4: f'(x) = x^x · (ln x + 1)")
    print(f"Passo 5: Calcular derivada: x^x · (ln x + 1)")
    return derivada

resposta_2h = derivada_h()
print(f"RESPOSTA (h): x^x · (ln x + 1)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(i) Derivada de sen u")
print("Contexto: Redes para processamento de sinais")
print("Problema: f(x) = sin(2x)")
print("-" * 50)

def derivada_i():
    f = sin(2*x)
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[sin(u)] = cos(u)·du/dx")
    print(f"Passo 2: u = 2x, du/dx = 2")
    print(f"Passo 3: f'(x) = cos(2x)·2 = 2cos(2x)")
    print(f"Passo 4: Calcular derivada: 2cos(2x)")
    return derivada

resposta_2i = derivada_i()
print(f"RESPOSTA (i): 2cos(2x)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(j) Derivada de cos u")
print("Contexto: Transformadas de Fourier em visão computacional")
print("Problema: f(x) = cos(x²)")
print("-" * 50)

def derivada_j():
    f = cos(x**2)
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[cos(u)] = -sin(u)·du/dx")
    print(f"Passo 2: u = x², du/dx = 2x")
    print(f"Passo 3: f'(x) = -sin(x²)·2x = -2x·sin(x²)")
    print(f"Passo 4: Calcular derivada: -2x·sin(x²)")
    return derivada

resposta_2j = derivada_j()
print(f"RESPOSTA (j): -2x·sin(x²)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(k) Derivada de tan u")
print("Contexto: Funções de ativação periódicas")
print("Problema: f(x) = tan(3x)")
print("-" * 50)

def derivada_k():
    f = tan(3*x)
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[tan(u)] = sec²(u)·du/dx")
    print(f"Passo 2: u = 3x, du/dx = 3")
    print(f"Passo 3: f'(x) = sec²(3x)·3 = 3sec²(3x)")
    print(f"Passo 4: Calcular derivada: 3sec²(3x)")
    return derivada

resposta_2k = derivada_k()
print(f"RESPOSTA (k): 3sec²(3x)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(l) Regra da cadeia")
print("Contexto: Backpropagation em redes profundas")
print("Problema: f(x) = ln(1 + e^x)")
print("-" * 50)

def derivada_l():
    f = sp.ln(1 + exp(x))
    derivada = diff(f, x)
    print(f"Passo 1: d/dx[ln(u)] = (1/u)·du/dx")
    print(f"Passo 2: u = 1 + e^x, du/dx = e^x")
    print(f"Passo 3: f'(x) = (1/(1+e^x))·e^x = e^x/(1+e^x)")
    print(f"Passo 4: Calcular derivada: e^x/(1+e^x)")
    return derivada

resposta_2l = derivada_l()
print(f"RESPOSTA (l): e^x/(1+e^x)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(m) Regra da cadeia + quociente")
print("Contexto: Normalização por lotes (BatchNorm)")
print("Problema: f(x) = sin(x)/(1 + cos(x))")
print("-" * 50)

def derivada_m():
    f = sin(x)/(1 + cos(x))
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar regra do quociente")
    print(f"Passo 2: u = sin(x), u' = cos(x)")
    print(f"Passo 3: v = 1 + cos(x), v' = -sin(x)")
    print(f"Passo 4: f'(x) = [cos(x)(1+cos(x)) - sin(x)(-sin(x))]/(1+cos(x))²")
    print(f"Passo 5: Simplificar: [cos(x) + cos²(x) + sin²(x)]/(1+cos(x))²")
    print(f"Passo 6: Usar identidade: cos²(x) + sin²(x) = 1")
    print(f"Passo 7: f'(x) = [cos(x) + 1]/(1+cos(x))² = 1/(1+cos(x))")
    print(f"Passo 8: Calcular derivada: 1/(1+cos(x))")
    return 1/(1 + cos(x))

resposta_2m = derivada_m()
print(f"RESPOSTA (m): 1/(1+cos(x))")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(n) Regra da cadeia + produto")
print("Contexto: Camadas densas com ativações exponenciais")
print("Problema: f(x) = x · e^(x²)")
print("-" * 50)

def derivada_n():
    f = x * exp(x**2)
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar regra do produto: d/dx[uv] = u'v + uv'")
    print(f"Passo 2: u = x, u' = 1")
    print(f"Passo 3: v = e^(x²), v' = e^(x²)·2x (regra da cadeia)")
    print(f"Passo 4: f'(x) = 1·e^(x²) + x·e^(x²)·2x")
    print(f"Passo 5: Simplificar: e^(x²) + 2x²e^(x²) = e^(x²)(1 + 2x²)")
    print(f"Passo 6: Calcular derivada: e^(x²)(1 + 2x²)")
    return derivada

resposta_2n = derivada_n()
print(f"RESPOSTA (n): e^(x²)(1 + 2x²)")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(o) Regra da cadeia + quociente trigonométrico")
print("Contexto: Dados sazonais com componentes trigonométricos")
print("Problema: f(x) = tan(2x)/x")
print("-" * 50)

def derivada_o():
    f = tan(2*x)/x
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar regra do quociente")
    print(f"Passo 2: u = tan(2x), u' = 2sec²(2x)")
    print(f"Passo 3: v = x, v' = 1")
    print(f"Passo 4: f'(x) = [2sec²(2x)·x - tan(2x)·1]/x²")
    print(f"Passo 5: Simplificar: [2x·sec²(2x) - tan(2x)]/x²")
    print(f"Passo 6: Calcular derivada: [2x·sec²(2x) - tan(2x)]/x²")
    return derivada

resposta_2o = derivada_o()
print(f"RESPOSTA (o): [2x·sec²(2x) - tan(2x)]/x²")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(p) Regra da cadeia + produto trigonométrico")
print("Contexto: Mecanismos de atenção em transformers")
print("Problema: f(x) = sin(2x) · cos(3x) · e^(x²)")
print("-" * 50)

def derivada_p():
    f = sin(2*x) * cos(3*x) * exp(x**2)
    derivada = diff(f, x)
    print(f"Passo 1: Aplicar regra do produto para três funções")
    print(f"Passo 2: d/dx[uvw] = u'vw + uv'w + uvw'")
    print(f"Passo 3: u = sin(2x), u' = 2cos(2x)")
    print(f"Passo 4: v = cos(3x), v' = -3sin(3x)")
    print(f"Passo 5: w = e^(x²), w' = 2x·e^(x²)")
    print(f"Passo 6: f'(x) = 2cos(2x)·cos(3x)·e^(x²) + sin(2x)·(-3sin(3x))·e^(x²) + sin(2x)·cos(3x)·2x·e^(x²)")
    print(f"Passo 7: Fatorar e^(x²)")
    print(f"Passo 8: Calcular derivada: e^(x²)[2cos(2x)cos(3x) - 3sin(2x)sin(3x) + 2xsin(2x)cos(3x)]")
    return derivada

resposta_2p = derivada_p()
print(f"RESPOSTA (p): e^(x²)[2cos(2x)cos(3x) - 3sin(2x)sin(3x) + 2xsin(2x)cos(3x)]")

import sympy as sp
from sympy import symbols, integrate, exp

# Definindo símbolos
x = symbols('x')

print("\n" + "=" * 60)
print("QUESTÃO 3 - INTEGRAIS")
print("=" * 60)

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(a) Integral da Soma")
print("Contexto: Área sob múltiplas curvas de aprendizado")
print("Problema: ∫(2x + 3x²) dx")
print("-" * 50)

def integral_a():
    f = 2*x + 3*x**2
    integral = integrate(f, x)
    print(f"Passo 1: Aplicar linearidade: ∫(2x + 3x²) dx = ∫2x dx + ∫3x² dx")
    print(f"Passo 2: ∫2x dx = 2·(x²/2) = x²")
    print(f"Passo 3: ∫3x² dx = 3·(x³/3) = x³")
    print(f"Passo 4: Resultado: x² + x³ + C")
    print(f"Passo 5: Calcular integral: {integral}")
    return integral

resposta_3a = integral_a()
print(f"RESPOSTA (a): {resposta_3a} + C")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(b) Integral por substituição")
print("Contexto: Valores esperados em inferência Bayesian")
print("Problema: ∫2x·e^(x²) dx")
print("-" * 50)

def integral_b():
    f = 2*x * exp(x**2)
    integral = integrate(f, x)
    print(f"Passo 1: Substituição: u = x², du = 2x dx")
    print(f"Passo 2: ∫2x·e^(x²) dx = ∫e^u du")
    print(f"Passo 3: ∫e^u du = e^u + C")
    print(f"Passo 4: Substituir de volta: e^(x²) + C")
    print(f"Passo 5: Calcular integral: {integral}")
    return integral

resposta_3b = integral_b()
print(f"RESPOSTA (b): {resposta_3b} + C")

# -------------------------------------------------------------------------
print("\n" + "-" * 50)
print("(c) Integral por partes")
print("Contexto: Cálculo de entropia em teoria da informação")
print("Problema: ∫x·e^x dx")
print("-" * 50)

def integral_c():
    f = x * exp(x)
    integral = integrate(f, x)
    print(f"Passo 1: Aplicar integração por partes: ∫u dv = uv - ∫v du")
    print(f"Passo 2: Escolher: u = x, dv = e^x dx")
    print(f"Passo 3: Calcular: du = dx, v = e^x")
    print(f"Passo 4: Aplicar fórmula: x·e^x - ∫e^x dx")
    print(f"Passo 5: ∫e^x dx = e^x")
    print(f"Passo 6: Resultado: x·e^x - e^x + C = e^x(x - 1) + C")
    print(f"Passo 7: Calcular integral: {integral}")
    return integral

resposta_3c = integral_c()
print(f"RESPOSTA (c): {resposta_3c} + C")