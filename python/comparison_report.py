import numpy as np
import matplotlib.pyplot as plt

def generate_comparison_report():
    """Генерация итогового отчета сравнения"""
    
    # Данные из теоретического анализа
    sizes = [64, 128, 256, 512, 1024, 2048]
    
    # Теоретическое количество операций
    standard_ops = [n**3 for n in sizes]
    strassen_ops = [n**np.log2(7) for n in sizes]
    
    # Относительная эффективность
    efficiency = [(1 - strassen/standard) * 100 for standard, strassen in zip(standard_ops, strassen_ops)]
    
    # Создание комплексного отчета
    fig = plt.figure(figsize=(16, 12))
    
    # 1. Основное сравнение
    ax1 = plt.subplot(2, 2, 1)
    x_pos = np.arange(len(sizes))
    width = 0.35
    
    bars1 = ax1.bar(x_pos - width/2, standard_ops, width, label='Стандартный O(n³)', alpha=0.7)
    bars2 = ax1.bar(x_pos + width/2, strassen_ops, width, label='Штрассен O(n²·⁸⁰⁷)', alpha=0.7)
    
    ax1.set_xlabel('Размер матрицы')
    ax1.set_ylabel('Операции (лог. масштаб)')
    ax1.set_title('Сравнение вычислительной сложности')
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels(sizes)
    ax1.set_yscale('log')
    ax1.legend()
    
    # Добавление значений на столбцы
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1e}', ha='center', va='bottom', rotation=45, fontsize=8)
    
    # 2. Эффективность
    ax2 = plt.subplot(2, 2, 2)
    ax2.plot(sizes, efficiency, 'g-o', linewidth=2, markersize=8)
    ax2.set_xlabel('Размер матрицы')
    ax2.set_ylabel('Экономия операций (%)')
    ax2.set_title('Эффективность алгоритма Штрассена')
    ax2.grid(True, alpha=0.3)
    
    # Добавление аннотаций
    for i, (n, eff) in enumerate(zip(sizes, efficiency)):
        ax2.annotate(f'{eff:.1f}%', (n, eff), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontweight='bold')
    
    # 3. Области применения
    ax3 = plt.subplot(2, 2, 3)
    applications = {
        'Малые матрицы (n < 64)': {'standard': 90, 'strassen': 10},
        'Средние матрицы (64 ≤ n < 512)': {'standard': 40, 'strassen': 60},
        'Большие матрицы (n ≥ 512)': {'standard': 10, 'strassen': 90}
    }
    
    categories = list(applications.keys())
    standard_percent = [apps['standard'] for apps in applications.values()]
    strassen_percent = [apps['strassen'] for apps in applications.values()]
    
    ax3.barh(categories, standard_percent, label='Стандартный', alpha=0.7)
    ax3.barh(categories, strassen_percent, left=standard_percent, label='Штрассен', alpha=0.7)
    ax3.set_xlabel('Рекомендуемое использование (%)')
    ax3.set_title('Области применения алгоритмов')
    ax3.legend()
    
    # 4. Сводная таблица характеристик
    ax4 = plt.subplot(2, 2, 4)
    ax4.axis('tight')
    ax4.axis('off')
    
    table_data = [
        ['Характеристика', 'Стандартный', 'Штрассен'],
        ['Сложность', 'O(n³)', 'O(n²·⁸⁰⁷)'],
        ['Память', 'O(n²)', 'O(n²) + доп.'],
        ['Константа', 'Малая', 'Большая'],
        ['Простота', 'Высокая', 'Средняя'],
        ['Параллелизм', 'Хороший', 'Отличный'],
        ['Использование', 'Универсальное', 'Большие матрицы']
    ]
    
    table = ax4.table(cellText=table_data, loc='center', cellLoc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)
    
    plt.tight_layout()
    plt.savefig('final_comparison_report.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Текстовый вывод
    print("\n" + "="*60)
    print("ИТОГОВЫЙ ОТЧЕТ СРАВНЕНИЯ АЛГОРИТМОВ")
    print("="*60)
    
    print("\nКЛЮЧЕВЫЕ ВЫВОДЫ:")
    print("✓ Алгоритм Штрассена асимптотически эффективнее")
    print("✓ Преимущество заметно для матриц размером > 1000")
    print("✓ Стандартный алгоритм лучше для небольших матриц")
    print("✓ Штрассен требует больше памяти для промежуточных вычислений")
    print("✓ На практике часто используют гибридный подход")
    
    print("\nРЕКОМЕНДАЦИИ:")
    print("1. n < 64: Использовать стандартный алгоритм")
    print("2. 64 ≤ n < 512: Рассмотреть гибридный подход") 
    print("3. n ≥ 512: Использовать алгоритм Штрассена")
    print("4. Для критичных по памяти задач: стандартный алгоритм")
    print("5. Для максимальной производительности на больших данных: Штрассен")

if __name__ == "__main__":
    generate_comparison_report()