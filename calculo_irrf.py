# 1. Classe de Dados: FaixaIRRF
class FaixaIRRF:
    """Representa uma faixa de cálculo na tabela do Imposto de Renda."""
    
    def __init__(self, limite_inferior_base, limite_superior_base, aliquota, parcela_deduzir):
        self.limite_inferior_base = limite_inferior_base
        self.limite_superior_base = limite_superior_base
        self.aliquota = aliquota 
        self.parcela_deduzir = parcela_deduzir

# ---

# 2. Classe de Agregação: Salario
class Salario:
    """Gerencia os valores de salário e descontos, calculando a Base do IRRF."""
    
    def __init__(self, salario_bruto, desconto_inss):
        self.salario_bruto = salario_bruto
        self.desconto_inss = desconto_inss
        
        # Atributo calculado: Salário Base (Bruto - INSS)
        self.salario_base_irrf = salario_bruto - desconto_inss
        
        # Atributo para armazenar o resultado do IRRF (inicialmente zero)
        self.valor_irrf = 0.0

    def registrar_irrf(self, irrf_calculado):
        """Armazena o IRRF calculado."""
        self.valor_irrf = irrf_calculado
        
    def calcular_liquido(self):
        """Calcula o valor final líquido após todos os descontos conhecidos."""
        return self.salario_base_irrf - self.valor_irrf

# ---

# 3. Classe de Lógica: CalculadoraIRRF
class CalculadoraIRRF:
    """Realiza o cálculo do IRRF com base nas faixas da tabela."""
    
    def __init__(self):
        self.tabela_irrf = self._carregar_tabela()

    def _carregar_tabela(self):
        """Carrega os dados da tabela anexa (Base de Cálculo)."""
        return [
            # Limites (Base de Cálculo), Alíquota (%), Parcela a Deduzir (R$)
            FaixaIRRF(0.00, 2428.80, 0.0, 0.00),          # Isento (0%)
            FaixaIRRF(2428.81, 2826.65, 7.5, 182.16),     # 7,5%
            FaixaIRRF(2826.66, 3751.05, 15.0, 394.16),    # 15%
            FaixaIRRF(3751.06, 4664.68, 22.5, 675.49),    # 22,5%
            FaixaIRRF(4664.69, float('inf'), 27.5, 908.73) # 27,5% (Acima)
        ]

    def calcular_irrf(self, salario_base):
        """
        Encontra a faixa e aplica a fórmula: (Salário Base * Alíquota) - Parcela a Deduzir.
        """
        
        faixa_encontrada = None
        # Itera sobre todas as faixas
        for faixa in self.tabela_irrf:
            
            # Verifica se o salário base está entre os limites da faixa
            if salario_base >= faixa.limite_inferior_base and salario_base <= faixa.limite_superior_base:
                faixa_encontrada = faixa
                break
            
        if faixa_encontrada is None:
            # Deve acontecer apenas se o salário for negativo ou se houver erro na tabela
            return 0.0
            
        # Converte a alíquota para decimal (ex: 7.5 -> 0.075)
        aliquota_decimal = faixa_encontrada.aliquota / 100.0
        
        # Aplica a fórmula do IRRF
        irrf_liquido = (salario_base * aliquota_decimal) - faixa_encontrada.parcela_deduzir
        
        # Retorna o valor, garantindo que não seja negativo (mínimo é 0.0)
        return max(0.0, irrf_liquido)

# ---

# 4. Bloco de Execução (Teste e Demonstração)
if __name__ == "__main__":
    
    # DADOS DO SEU EXEMPLO (Salário Bruto e Desconto INSS)
    salario_bruto = 3000.00
    desconto_inss = 258.83

    # 1. Cria o objeto Salario
    # O objeto Salario já calcula a Base de Cálculo do IRRF internamente.
    meu_salario = Salario(salario_bruto, desconto_inss)
    
    # 2. Cria a Calculadora IRRF
    calculadora_irrf = CalculadoraIRRF()

    # 3. Calcula o IRRF usando o Salario Base do objeto Salario
    irrf_calculado = calculadora_irrf.calcular_irrf(meu_salario.salario_base_irrf)

    # 4. REGISTRA o resultado de volta no objeto Salario
    meu_salario.registrar_irrf(irrf_calculado)
    
    # 5. Imprime o resumo
    print(f"\n--- Resumo do Cálculo de IRRF (POO) ---")
    print(f"Salário Bruto: R$ {meu_salario.salario_bruto:.2f}")
    print(f"Desconto INSS: R$ {meu_salario.desconto_inss:.2f}")
    print("---------------------------------------")
    print(f"Base de Cálculo do IRRF: R$ {meu_salario.salario_base_irrf:.2f}")
    print(f"Desconto IRRF: R$ {meu_salario.valor_irrf:.2f}")
    print(f"Salário Líquido Final: R$ {meu_salario.calcular_liquido():.2f}")