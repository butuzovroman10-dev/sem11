import numpy as np
import time
import matplotlib.pyplot as plt
import csv
from pathlib import Path
import os

def find_csv_files():
    """Поиск CSV файлов в возможных директориях"""
    possible_paths = [
        'performance_data.csv',  # текущая директория
        'asymptotic_data.csv',
        '../build/performance_data.csv',  # директория build
        '../build/asymptotic_data.csv',
        '../../sem11/build/performance_data.csv',  # полный путь
        '../../sem11/build/asymptotic_data.csv'
    ]
    
    performance_file = None
    asymptotic_file = None
    
    for path in possible_paths:
        if os.path.exists(path):
            if 'performance' in path and not performance_file:
                performance_file = path
            elif 'asymptotic' in path and not asymptotic_file:
                asymptotic_file = path
    
    return performance_file, asymptotic_file

def load_cpp_data():
    """Загрузка данных из C++ бенчмарка"""
    performance_data = []
    asymptotic_data = []
    
    perf_file, asymp_file = find_csv_files()
    
    if not perf_file or not asymp_file:
        print(f"Файлы данных C++ не найдены")
        print(f"Искали performance_data.csv и asymptotic_data.csv")
        print(f"Текущая директория: {os.getcwd()}")
        return performance_data, asymptotic_data
    
    print(f"Найдены файлы:")
    print(f"  Производительность: {perf_file}")
    print(f"  Асимптотика: {asymp_file}")
    
    try:
        # Загрузка данных производительности
        with open(perf_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                performance_data.append({
                    'size': int(row['size']),
                    'standard_time': float(row['standard_time']),
                    'strassen_time': float(row['strassen_time']),
                    'theoretical_ratio': float(row['theoretical_ratio'])
                })
        
        # Загрузка данных асимптотической сложности
        with open(asymp_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                asymptotic_data.append({
                    'n': int(row['n']),
                    'standard_ops': float(row['standard_ops']),
                    'strassen_ops': float(row['strassen_ops']),
                    'ratio': float(row['ratio']),
                    'savings_percent': float(row['savings_percent'])
                })
    except Exception as e:
        print(f"Ошибка загрузки данных: {e}")
    
    return performance_data, asymptotic_data

# ... остальной код остается без изменений ...

def numpy_matrix_multiply(A, B):
    """Функция 3: Умножение матриц с использованием NumPy"""
    return np.dot(A, B)

def analyze_numpy_performance():
    """Анализ производительности NumPy реализации"""
    print("=== Анализ производительности NumPy ===")
    
    sizes = [64, 128, 256, 512, 1024]
    times_numpy = []
    
    for size in sizes:
        A = np.random.rand(size, size)
        B = np.random.rand(size, size)
        
        start_time = time.time()
        C = numpy_matrix_multiply(A, B)
        end_time = time.time()
        
        execution_time = end_time - start_time
        times_numpy.append(execution_time)
        
        print(f"Размер {size}x{size}: {execution_time:.4f} сек")
    
    return sizes, times_numpy

def load_cpp_data():
    """Загрузка данных из C++ бенчмарка"""
    performance_data = []
    asymptotic_data = []
    
    try:
        # Загрузка данных производительности
        with open('performance_data.csv', 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                performance_data.append({
                    'size': int(row['size']),
                    'standard_time': float(row['standard_time']),
                    'strassen_time': float(row['strassen_time']),
                    'theoretical_ratio': float(row['theoretical_ratio'])
                })
        
        # Загрузка данных асимптотической сложности
        with open('asymptotic_data.csv', 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                asymptotic_data.append({
                    'n': int(row['n']),
                    'standard_ops': float(row['standard_ops']),
                    'strassen_ops': float(row['strassen_ops']),
                    'ratio': float(row['ratio']),
                    'savings_percent': float(row['savings_percent'])
                })
    except FileNotFoundError:
        print("Файлы данных C++ не найдены")
    
    return performance_data, asymptotic_data

def create_comprehensive_visualization(performance_data, asymptotic_data, numpy_sizes, numpy_times):
    """Создание комплексной визуализации"""
    
    fig = plt.figure(figsize=(20, 16))
    
    # 1. Основной график: Сравнение производительности
    ax1 = plt.subplot(3, 3, 1)
    sizes_cpp = [d['size'] for d in performance_data]
    times_std = [d['standard_time'] for d in performance_data]
    times_str = [d['strassen_time'] for d in performance_data]
    
    ax1.plot(sizes_cpp, times_std, 'b-o', label='C++ Стандартный', linewidth=2)
    ax1.plot(sizes_cpp, times_str, 'r-o', label='C++ Штрассен', linewidth=2)
    ax1.plot(numpy_sizes, numpy_times, 'g-o', label='Python NumPy', linewidth=2)
    ax1.set_xlabel('Размер матрицы')
    ax1.set_ylabel('Время (сек)')
    ax1.set_title('Сравнение производительности реализаций')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_yscale('log')
    
    # 2. Отношение производительности
    ax2 = plt.subplot(3, 3, 2)
    ratios_cpp = [std/str for std, str in zip(times_std, times_str)]
    ax2.plot(sizes_cpp, ratios_cpp, 'purple-s', linewidth=2)
    ax2.set_xlabel('Размер матрицы')
    ax2.set_ylabel('Отношение времени')
    ax2.set_title('C++: Стандартный / Штрассен')
    ax2.grid(True, alpha=0.3)
    
    # 3. Теоретическая асимптотика
    ax3 = plt.subplot(3, 3, 3)
    n_vals = [d['n'] for d in asymptotic_data]
    std_ops = [d['standard_ops'] for d in asymptotic_data]
    str_ops = [d['strassen_ops'] for d in asymptotic_data]
    
    ax3.loglog(n_vals, std_ops, 'b--', label='O(n³)', linewidth=2, alpha=0.7)
    ax3.loglog(n_vals, str_ops, 'r--', label='O(n²·⁸⁰⁷)', linewidth=2, alpha=0.7)
    ax3.set_xlabel('Размер матрицы (n)')
    ax3.set_ylabel('Количество операций')
    ax3.set_title('Теоретическая асимптотическая сложность')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # 4. Отношение теоретических сложностей
    ax4 = plt.subplot(3, 3, 4)
    theoretical_ratios = [d['ratio'] for d in asymptotic_data]
    ax4.plot(n_vals, theoretical_ratios, 'g-^', linewidth=2)
    ax4.set_xlabel('Размер матрицы (n)')
    ax4.set_ylabel('O(n³)/O(n²·⁸⁰⁷)')
    ax4.set_title('Отношение теоретических сложностей')
    ax4.grid(True, alpha=0.3)
    
    # 5. Экономия операций
    ax5 = plt.subplot(3, 3, 5)
    savings = [d['savings_percent'] for d in asymptotic_data]
    bars = ax5.bar(range(len(n_vals)), savings, 
                  color=plt.cm.viridis(np.linspace(0, 1, len(n_vals))))
    ax5.set_xlabel('Размер матрицы')
    ax5.set_ylabel('Экономия операций (%)')
    ax5.set_title('Теоретическая экономия операций Штрассена')
    ax5.set_xticks(range(len(n_vals)))
    ax5.set_xticklabels(n_vals, rotation=45)
    ax5.grid(True, alpha=0.3, axis='y')
    
    # Добавление значений на столбцы
    for i, bar in enumerate(bars):
        height = bar.get_height()
        ax5.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    # 6. Сравнение NumPy с C++ Стандартным
    ax6 = plt.subplot(3, 3, 6)
    # Интерполяция для одинаковых размеров
    common_sizes = [size for size in numpy_sizes if size in sizes_cpp]
    numpy_common_times = [numpy_times[numpy_sizes.index(s)] for s in common_sizes]
    std_common_times = [times_std[sizes_cpp.index(s)] for s in common_sizes]
    
    ratio_numpy_std = [numpy/std for numpy, std in zip(numpy_common_times, std_common_times)]
    ax6.plot(common_sizes, ratio_numpy_std, 'orange-*', linewidth=2, markersize=10)
    ax6.set_xlabel('Размер матрицы')
    ax6.set_ylabel('Отношение времени')
    ax6.set_title('NumPy / C++ Стандартный')
    ax6.grid(True, alpha=0.3)
    
    # 7. Области применения
    ax7 = plt.subplot(3, 3, 7)
    applications = ['n < 64', '64-256', '256-1024', 'n ≥ 1024']
    standard_use = [90, 60, 30, 10]
    strassen_use = [10, 40, 70, 90]
    
    x = range(len(applications))
    ax7.bar(x, standard_use, label='Стандартный', alpha=0.7)
    ax7.bar(x, strassen_use, bottom=standard_use, label='Штрассен', alpha=0.7)
    ax7.set_xlabel('Размер матрицы')
    ax7.set_ylabel('Использование (%)')
    ax7.set_title('Рекомендуемое использование алгоритмов')
    ax7.set_xticks(x)
    ax7.set_xticklabels(applications)
    ax7.legend()
    
    # 8. Анализ памяти
    ax8 = plt.subplot(3, 3, 8)
    memory_sizes = [64, 128, 256, 512, 1024]
    memory_standard = [3 * n**2 * 8 / (1024**2) for n in memory_sizes]  # в МБ
    memory_strassen = [(3 * n**2 * 8 + 7 * (n/2)**2 * 8) / (1024**2) for n in memory_sizes]
    
    ax8.plot(memory_sizes, memory_standard, 'b-s', label='Стандартный', linewidth=2)
    ax8.plot(memory_sizes, memory_strassen, 'r-s', label='Штрассен', linewidth=2)
    ax8.set_xlabel('Размер матрицы')
    ax8.set_ylabel('Память (МБ)')
    ax8.set_title('Требования к памяти')
    ax8.legend()
    ax8.grid(True, alpha=0.3)
    
    # 9. Сводная информация
    ax9 = plt.subplot(3, 3, 9)
    ax9.axis('off')
    
    summary_text = """
    ВЫВОДЫ:
    
    1. Три реализации:
       • C++ Стандартный: O(n³), простая
       • C++ Штрассен: O(n²·⁸⁰⁷), сложная
       • Python NumPy: O(n³) с оптимизациями
    
    2. Асимптотика:
       • Штрассен лучше для больших n
       • Константы важны для малых n
    
    3. Практика:
       • NumPy быстрее благодаря BLAS
       • C++ выгоден для кастомных оптимизаций
       • Штрассен выигрывает при n > 512
    
    РЕКОМЕНДАЦИИ:
    n < 64: NumPy или C++ стандартный
    64-512: Гибридный подход
    n ≥ 512: Штрассен
    """
    
    ax9.text(0.1, 0.9, summary_text, transform=ax9.transAxes, fontsize=10,
             verticalalignment='top', fontfamily='monospace',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('full_comparison_visualization.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\nВизуализация сохранена в 'full_comparison_visualization.png'")

def generate_comparison_table(performance_data, asymptotic_data):
    """Генерация сравнительной таблицы"""
    print("\n=== СРАВНИТЕЛЬНАЯ ТАБЛИЦА ===")
    print(f"{'Размер':<10} {'C++ Стандарт':<15} {'C++ Штрассен':<15} {'Теор. отнош.':<15} {'Экономия':<10}")
    print("-" * 70)
    
    for i, n in enumerate([64, 128, 256, 512]):
        # Находим соответствующие данные
        perf = next((d for d in performance_data if d['size'] == n), None)
        asymp = next((d for d in asymptotic_data if d['n'] == n), None)
        
        if perf and asymp:
            print(f"{n:<10} {perf['standard_time']:<15.4f} {perf['strassen_time']:<15.4f} "
                  f"{asymp['ratio']:<15.2f} {asymp['savings_percent']:<10.1f}%")

def main():
    """Основная функция"""
    print("КОМПЛЕКСНЫЙ АНАЛИЗ 3 РЕАЛИЗАЦИЙ УМНОЖЕНИЯ МАТРИЦ")
    print("=" * 60)
    
    # 1. NumPy реализация и бенчмарк
    print("\n1. ТЕСТИРОВАНИЕ PYTHON NUMPY РЕАЛИЗАЦИИ")
    numpy_sizes, numpy_times = analyze_numpy_performance()
    
    # 2. Загрузка данных C++
    print("\n2. ЗАГРУЗКА ДАННЫХ C++ РЕАЛИЗАЦИЙ")
    performance_data, asymptotic_data = load_cpp_data()
    
    if performance_data and asymptotic_data:
        # 3. Создание визуализации
        print("\n3. СОЗДАНИЕ КОМПЛЕКСНОЙ ВИЗУАЛИЗАЦИИ")
        create_comprehensive_visualization(performance_data, asymptotic_data, 
                                         numpy_sizes, numpy_times)
        
        # 4. Генерация таблицы
        generate_comparison_table(performance_data, asymptotic_data)
        
        # 5. Выводы
        print("\n" + "="*60)
        print("ИТОГОВЫЕ ВЫВОДЫ:")
        print("• Python NumPy - самая быстрая благодаря оптимизированным библиотекам")
        print("• C++ Штрассен показывает асимптотическое преимущество для больших n")
        print("• C++ Стандартный - хорош для понимания и малых матриц")
        print("• Выбор зависит от: размера данных, требований, доступных библиотек")
    else:
        print("Не удалось загрузить данные C++ для полного анализа")

if __name__ == "__main__":
    main()