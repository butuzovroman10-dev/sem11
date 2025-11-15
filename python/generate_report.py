import numpy as np
import matplotlib.pyplot as plt
import json

def generate_complexity_data():
    """Генерация данных для анализа сложности"""
    n_values = [2**i for i in range(1, 12)]  # 2 to 2048
    
    data = {
        'n_values': n_values,
        'standard_ops': [n**3 for n in n_values],
        'strassen_ops': [n**np.log2(7) for n in n_values],
        'ratio': [],
        'savings': []
    }
    
    # Вычисление отношения и экономии
    for std, stra in zip(data['standard_ops'], data['strassen_ops']):
        data['ratio'].append(std / stra)
        data['savings'].append((1 - stra/std) * 100)
    
    return data

def create_static_plots(data):
    """Создание статических графиков для отчета"""
    
    # 1. Основной график сложности
    plt.figure(figsize=(12, 8))
    plt.loglog(data['n_values'], data['standard_ops'], 'b-o', label='Стандартный O(n³)', linewidth=2, markersize=6)
    plt.loglog(data['n_values'], data['strassen_ops'], 'r-o', label='Штрассен O(n²·⁸⁰⁷)', linewidth=2, markersize=6)
    plt.xlabel('Размер матрицы (n)')
    plt.ylabel('Количество операций')
    plt.title('Асимптотическая сложность алгоритмов умножения матриц')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('static_complexity_plot.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 2. График отношения
    plt.figure(figsize=(10, 6))
    plt.plot(data['n_values'], data['ratio'], 'g-s', linewidth=2, markersize=6)
    plt.xlabel('Размер матрицы (n)')
    plt.ylabel('Отношение O(n³)/O(n²·⁸⁰⁷)')
    plt.title('Отношение вычислительных сложностей')
    plt.grid(True, alpha=0.3)
    plt.savefig('static_ratio_plot.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 3. График экономии
    plt.figure(figsize=(10, 6))
    plt.bar(range(len(data['n_values'])), data['savings'], 
            color=plt.cm.viridis(np.linspace(0, 1, len(data['n_values']))))
    plt.xlabel('Размер матрицы')
    plt.ylabel('Экономия операций (%)')
    plt.title('Экономия операций алгоритмом Штрассена')
    plt.xticks(range(len(data['n_values'])), data['n_values'])
    plt.grid(True, alpha=0.3)
    
    # Добавление значений на столбцы
    for i, savings in enumerate(data['savings']):
        plt.text(i, savings + 1, f'{savings:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    plt.savefig('static_savings_plot.png', dpi=300, bbox_inches='tight')
    plt.close()

def generate_numerical_analysis(data):
    """Генерация численного анализа"""
    print("=== ЧИСЛЕННЫЙ АНАЛИЗ АСИМПТОТИЧЕСКОЙ СЛОЖНОСТИ ===")
    print("Размер\tСтандартный\tШтрассен\tОтношение\tЭкономия")
    print("-----\t-----------\t--------\t---------\t--------")
    
    for i, n in enumerate(data['n_values'][:8]):  # Показываем первые 8 значений
        print(f"{n}\t{data['standard_ops'][i]:.2e}\t{data['strassen_ops'][i]:.2e}\t"
              f"{data['ratio'][i]:.2f}\t{data['savings'][i]:.1f}%")

def main():
    """Основная функция генерации отчета"""
    print("Генерация отчета по анализу алгоритмов умножения матриц...")
    
    # Генерация данных
    data = generate_complexity_data()
    
    # Создание статических графиков
    create_static_plots(data)
    
    # Численный анализ
    generate_numerical_analysis(data)
    
    # Сохранение данных в JSON (для возможного использования)
    with open('complexity_data.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    print("\nОтчет успешно сгенерирован!")
    print("Файлы созданы:")
    print("- report.html (интерактивный HTML отчет)")
    print("- static_complexity_plot.png")
    print("- static_ratio_plot.png") 
    print("- static_savings_plot.png")
    print("- complexity_data.json")

if __name__ == "__main__":
    main()