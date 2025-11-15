import numpy as np
import time
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.optimize import curve_fit

def theoretical_complexity_analysis():
    """Расширенный анализ теоретической сложности"""
    print("=== РАСШИРЕННЫЙ АНАЛИЗ ВЫЧИСЛИТЕЛЬНОЙ СЛОЖНОСТИ ===")
    
    # Размеры матриц для анализа
    n_values = np.array([2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048])
    
    # Теоретические сложности
    standard_ops = n_values ** 3
    strassen_ops = n_values ** np.log2(7)
    strassen_naive = 7 * (n_values/2) ** np.log2(7)  # С учетом рекурсии
    
    # Создание графиков
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
    
    # График 1: Абсолютные значения
    ax1.plot(n_values, standard_ops, 'b-o', label='Стандартный O(n³)', linewidth=2)
    ax1.plot(n_values, strassen_ops, 'r-o', label='Штрассен O(n²·⁸⁰⁷)', linewidth=2)
    ax1.set_xlabel('Размер матрицы (n)')
    ax1.set_ylabel('Количество операций')
    ax1.set_title('Абсолютная вычислительная сложность')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_yscale('log')
    
    # График 2: Отношение сложностей
    ratio = standard_ops / strassen_ops
    ax2.plot(n_values, ratio, 'g-s', linewidth=2)
    ax2.set_xlabel('Размер матрицы (n)')
    ax2.set_ylabel('O(n³) / O(n²·⁸⁰⁷)')
    ax2.set_title('Отношение вычислительных сложностей')
    ax2.grid(True, alpha=0.3)
    
    # График 3: Логарифмический масштаб
    ax3.loglog(n_values, standard_ops, 'b-o', label='O(n³)', linewidth=2)
    ax3.loglog(n_values, strassen_ops, 'r-o', label='O(n²·⁸⁰⁷)', linewidth=2)
    ax3.set_xlabel('log(n)')
    ax3.set_ylabel('log(Операции)')
    ax3.set_title('Логарифмический масштаб')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # График 4: Экономия операций
    savings = (1 - strassen_ops/standard_ops) * 100
    ax4.plot(n_values, savings, 'm-^', linewidth=2)
    ax4.set_xlabel('Размер матрицы (n)')
    ax4.set_ylabel('Экономия операций (%)')
    ax4.set_title('Экономия операций алгоритмом Штрассена')
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('advanced_complexity_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Вывод численных результатов
    print("\nЧисленный анализ:")
    print("Размер\tСтандартный\tШтрассен\tОтношение\tЭкономия")
    print("-----\t-----------\t--------\t---------\t--------")
    for i, n in enumerate(n_values[:8]):  # Показываем первые 8 значений
        print(f"{n}\t{standard_ops[i]:.2e}\t{strassen_ops[i]:.2e}\t"
              f"{ratio[i]:.2f}\t{savings[i]:.1f}%")

def practical_performance_analysis():
    """Практический анализ производительности с NumPy"""
    print("\n=== ПРАКТИЧЕСКИЙ АНАЛИЗ ПРОИЗВОДИТЕЛЬНОСТИ ===")
    
    sizes = [64, 128, 256, 512]
    times_standard = []
    
    for size in sizes:
        # Генерация случайных матриц
        A = np.random.rand(size, size)
        B = np.random.rand(size, size)
        
        # Измерение времени
        start_time = time.time()
        C = np.dot(A, B)
        end_time = time.time()
        
        execution_time = end_time - start_time
        times_standard.append(execution_time)
        
        print(f"Размер {size}x{size}: {execution_time:.4f} сек")
    
    # Аппроксимация сложности
    def cubic_model(x, a, b):
        return a * x**3 + b
    
    def strassen_model(x, a, b):
        return a * x**np.log2(7) + b
    
    x_data = np.array(sizes)
    y_data = np.array(times_standard)
    
    # Подбор параметров моделей
    try:
        popt_cubic, _ = curve_fit(cubic_model, x_data, y_data)
        popt_strassen, _ = curve_fit(strassen_model, x_data, y_data)
        
        # Экстраполяция на большие размеры
        x_pred = np.linspace(64, 1024, 50)
        y_pred_cubic = cubic_model(x_pred, *popt_cubic)
        y_pred_strassen = strassen_model(x_pred, *popt_strassen)
        
        # Визуализация
        plt.figure(figsize=(12, 8))
        
        plt.subplot(2, 2, 1)
        plt.plot(sizes, times_standard, 'bo-', label='Измеренное время', linewidth=2)
        plt.xlabel('Размер матрицы')
        plt.ylabel('Время (сек)')
        plt.title('Практическая производительность (NumPy)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.subplot(2, 2, 2)
        plt.plot(x_pred, y_pred_cubic, 'r-', label='O(n³) аппроксимация', alpha=0.7)
        plt.plot(x_pred, y_pred_strassen, 'g-', label='O(n²·⁸⁰⁷) аппроксимация', alpha=0.7)
        plt.plot(sizes, times_standard, 'bo-', label='Измерения', linewidth=2)
        plt.xlabel('Размер матрицы')
        plt.ylabel('Время (сек)')
        plt.title('Аппроксимация сложности')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.subplot(2, 2, 3)
        ratio_pred = y_pred_cubic / y_pred_strassen
        plt.plot(x_pred, ratio_pred, 'purple', linewidth=2)
        plt.xlabel('Размер матрицы')
        plt.ylabel('Отношение времени')
        plt.title('Прогнозируемое преимущество Штрассена')
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('practical_performance_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    except Exception as e:
        print(f"Аппроксимация не удалась: {e}")

def memory_complexity_analysis():
    """Анализ требований к памяти"""
    print("\n=== АНАЛИЗ ТРЕБОВАНИЙ К ПАМЯТИ ===")
    
    n_values = np.array([64, 128, 256, 512, 1024, 2048])
    
    # Память для хранения матриц (в байтах, double = 8 байт)
    memory_standard = 3 * n_values**2 * 8  # A, B, C матрицы
    memory_strassen = 3 * n_values**2 * 8 + 7 * (n_values/2)**2 * 8  # + промежуточные матрицы
    
    # Конвертация в мегабайты
    memory_standard_mb = memory_standard / (1024**2)
    memory_strassen_mb = memory_strassen / (1024**2)
    
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    plt.plot(n_values, memory_standard_mb, 'b-o', label='Стандартный', linewidth=2)
    plt.plot(n_values, memory_strassen_mb, 'r-o', label='Штрассен', linewidth=2)
    plt.xlabel('Размер матрицы')
    plt.ylabel('Память (МБ)')
    plt.title('Требования к памяти')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(1, 2, 2)
    memory_ratio = memory_strassen_mb / memory_standard_mb
    plt.plot(n_values, memory_ratio, 'g-s', linewidth=2)
    plt.xlabel('Размер матрицы')
    plt.ylabel('Отношение памяти')
    plt.title('Относительные требования к памяти\n(Штрассен / Стандартный)')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('memory_complexity_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("Анализ памяти:")
    print("Размер\tСтандарт(МБ)\tШтрассен(МБ)\tОтношение")
    for i, n in enumerate(n_values):
        print(f"{n}\t{memory_standard_mb[i]:.1f}\t\t{memory_strassen_mb[i]:.1f}\t\t{memory_ratio[i]:.2f}")

def main():
    """Основная функция анализа"""
    print("КОМПЛЕКСНЫЙ АНАЛИЗ АЛГОРИТМОВ УМНОЖЕНИЯ МАТРИЦ")
    print("=" * 50)
    
    # Теоретический анализ
    theoretical_complexity_analysis()
    
    # Практический анализ
    practical_performance_analysis()
    
    # Анализ памяти
    memory_complexity_analysis()
    
    # Выводы
    print("\n" + "="*50)
    print("ВЫВОДЫ:")
    print("1. Алгоритм Штрассена имеет лучшую асимптотическую сложность O(n²·⁸⁰⁷)")
    print("2. Преимущество становится значительным для больших матриц (n > 1000)")
    print("3. Алгоритм требует дополнительной памяти для промежуточных матриц")
    print("4. На практике константные множители могут нивелировать преимущество")
    print("5. Для небольших матриц стандартный алгоритм часто эффективнее")
    print("6. Оптимальный подход: гибридный (Штрассен + стандартный для маленьких блоков)")

if __name__ == "__main__":
    main()